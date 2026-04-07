import os
import re
import json
from typing import List, Dict, Any, Optional
from src.core.llm_provider import LLMProvider
from src.telemetry.logger import logger

def sanitize_unicode(text: str) -> str:
    """
    Xử lý chuỗi Unicode một cách an toàn.
    Loại bỏ các surrogate characters không hợp lệ.
    """
    if not isinstance(text, str):
        return str(text)
    
    try:
        # Encode to UTF-8 bytes, sau đó decode lại để loại bỏ surrogate chars
        return text.encode('utf-8', 'replace').decode('utf-8', 'ignore')
    except (UnicodeEncodeError, UnicodeDecodeError):
        # Fallback: sử dụng 'ignore' mode để loại bỏ các ký tự không thể xử lý
        return ''.join(char for char in text if ord(char) < 0xDC80 or ord(char) > 0xDCFF)

class ReActAgent:
    """
    A ReAct-style Agent that follows the Thought-Action-Observation loop.
    Implements stock price Q&A capability with robust error handling.
    """
    
    def __init__(self, llm: LLMProvider, tools: List[Dict[str, Any]], max_steps: int = 5):
        self.llm = llm
        self.tools = tools
        self.max_steps = max_steps
        self.history = []

    def get_system_prompt(self) -> str:
        """
        System prompt that instructs the agent to follow ReAct format.
        Includes tool descriptions and clear formatting requirements.
        """
        tool_descriptions = "\n".join([f"- {t['name']}: {t['description']}" for t in self.tools])
        return f"""You are a stock market assistant that answers questions about stock prices.
        You have access to the following tools:

        {tool_descriptions}

        Answer user's questions by using these tools. Follow this exact format at each step:

        Thought: <your reasoning about what to do next>
        Action: <tool_name>(<argument1>, <argument2>, ...)
        Observation: <result from the tool>

        If you need to use multiple tools, repeat the Thought/Action/Observation cycle as needed.

        When you have enough information to answer the user's question, provide:
        Final Answer: <your complete answer>

        Important:
        - Be precise with ticker symbols (uppercase)
        - Parse dates carefully (YYYY-MM-DD format)
        - If a tool returns no data, try alternative approaches
        - Always provide a definitive answer in the Final Answer section"""

    def run(self, user_input: str) -> Dict[str, Any]:
        """
        Main ReAct loop that processes user input through thought-action cycles.
        Returns a dictionary containing the final answer and the workflow trace.
        """
        # Xử lý Unicode an toàn ngay từ đầu
        user_input = sanitize_unicode(user_input)
        
        logger.log_event("AGENT_START", {"input": user_input, "model": self.llm.model_name})
        
        full_prompt = user_input
        steps = 0
        final_answer = None
        trace = []

        while steps < self.max_steps:
            # Generate LLM response
            result = self.llm.generate(full_prompt, system_prompt=self.get_system_prompt())
            response_content = sanitize_unicode(result.get("content", ""))
            
            # Extract Thought for tracing
            thought_match = re.search(r"Thought:\s*(.+?)(?:\n|$)", response_content, re.IGNORECASE)
            thought = thought_match.group(1).strip() if thought_match else "Thinking..."

            # Check if Final Answer is present
            final_answer_match = re.search(
                r"Final Answer:\s*(.+?)(?:\n|$)",
                response_content,
                re.IGNORECASE | re.DOTALL
            )
            
            if final_answer_match:
                final_answer = final_answer_match.group(1).strip()
                trace.append({"step": steps + 1, "thought": thought, "answer": final_answer})
                logger.log_event("AGENT_FINAL_ANSWER", {"answer": final_answer[:200], "steps": steps})
                break

            # Parse Action from response
            action_match = re.search(
                r"Action:\s*(\w+)\(([^)]*)\)",
                response_content,
                re.IGNORECASE
            )

            if action_match:
                tool_name = action_match.group(1).strip()
                args_str = action_match.group(2).strip()
                
                logger.log_event("TOOL_CALL", {"tool": tool_name, "args": args_str})
                
                # Execute the tool
                observation = self._execute_tool(tool_name, args_str)
                
                trace.append({
                    "step": steps + 1,
                    "thought": thought,
                    "action": f"{tool_name}({args_str})",
                    "observation": observation
                })

                logger.log_event("TOOL_OBSERVATION", {
                    "tool": tool_name,
                    "observation": observation[:500]
                })

                # Append observation to prompt for next iteration
                full_prompt += f"\n{response_content}\nObservation: {observation}"
            else:
                # No action found, but also no final answer - this might be an error
                logger.log_event("PARSE_ERROR", {
                    "step": steps,
                    "response": response_content[:200]
                })
                trace.append({"step": steps + 1, "thought": thought, "error": "Unable to parse action"})
                # Encourage the agent to provide a final answer
                full_prompt += f"\n{response_content}\nObservation: Unable to parse action. Please provide your Final Answer."
            
            steps += 1

        if final_answer is None:
            final_answer = "I could not find the answer to your question within the maximum steps allowed."
            logger.log_event("AGENT_TIMEOUT", {"steps": steps})

        logger.log_event("AGENT_END", {"steps": steps, "answer": final_answer[:200]})
        
        return {
            "answer": final_answer,
            "trace": trace
        }

    def _execute_tool(self, tool_name: str, args_str: str) -> str:
        """
        Execute a tool by name and arguments.
        Supports dynamic argument parsing and multiple tools.
        """
        # Sanitize inputs
        tool_name = sanitize_unicode(tool_name)
        args_str = sanitize_unicode(args_str)
        
        # Parse arguments - handle quoted and unquoted strings
        args = self._parse_args(args_str)
        
        for tool in self.tools:
            if tool['name'].lower() == tool_name.lower():
                try:
                    # Call the tool function with parsed arguments
                    func = tool.get('func')
                    if callable(func):
                        result = func(*args)
                        return sanitize_unicode(str(result))
                except Exception as e:
                    error_msg = f"Error executing {tool_name}: {str(e)}"
                    logger.log_event("TOOL_ERROR", {"tool": tool_name, "error": str(e)})
                    return sanitize_unicode(error_msg)
        
        return f"Tool '{tool_name}' not found. Available tools: {[t['name'] for t in self.tools]}"

    def _parse_args(self, args_str: str) -> list:
        """
        Parse arguments from a string like 'AAPL, 2024-01-15'
        Handles quoted strings and different data types.
        """
        if not args_str or args_str.strip() == "":
            return []
        
        args = []
        # Split by comma but respect quoted strings
        parts = re.split(r',\s*', args_str.strip())
        
        for part in parts:
            part = part.strip()
            # Remove quotes if present
            if (part.startswith('"') and part.endswith('"')) or \
               (part.startswith("'") and part.endswith("'")):
                part = part[1:-1]
            args.append(part)
        
        return args
