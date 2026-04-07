# Stock Price ReAct Agent - Implementation Guide

## 📋 Overview

This implementation provides a **ReAct (Reasoning + Acting) Agent** that can answer questions about stock prices for any ticker on any date. The agent uses an agentic loop to reason through multi-step problems and call tools to fetch real stock market data.

## 🎯 Key Components

### 1. **ReAct Agent** (`src/agent/agent.py`)
The core agent implementing the Thought-Action-Observation loop:
- Generates reasoning steps (Thought)
- Identifies which tool to use (Action)
- Executes tools and processes results (Observation)
- Returns final answers

**Key Methods:**
- `run(user_input)` - Main ReAct loop engine
- `get_system_prompt()` - Instructions for the LLM
- `_execute_tool()` - Dynamic tool execution
- `_parse_args()` - Parse arguments from LLM output

### 2. **Stock Price Tools** (`src/tools/stocks.py`)
Three specialized tools for stock queries:

1. **`get_stock_price(ticker, date)`**
   - Fetch prices for a specific date
   - Returns: Open, Close, High, Low, Volume
   - Example: `get_stock_price('AAPL', '2024-01-15')`

2. **`get_stock_price_range(ticker, start_date, end_date)`**
   - Analyze price trends over a period
   - Returns: Average, Min, Max, Percentage Change
   - Example: `get_stock_price_range('MSFT', '2024-01-01', '2024-01-31')`

3. **`compare_stock_prices(ticker1, ticker2, date)`**
   - Compare two stocks on the same date
   - Returns: Prices and percentage difference
   - Example: `compare_stock_prices('AAPL', 'GOOGL', '2024-01-15')`

### 3. **Demo Script** (`main.py`)
Provides interactive and demonstration modes for testing the agent.

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

The key packages are:
- `openai` - For GPT models
- `yfinance` - For real stock price data
- `python-dotenv` - For environment variables

### 2. Configure Environment
Create a `.env` file based on `.env.example`:

```env
# Choose your LLM provider
DEFAULT_PROVIDER=openai
DEFAULT_MODEL=gpt-4o
OPENAI_API_KEY=your_api_key_here

# Or use local Phi-3 model
# DEFAULT_PROVIDER=local
# LOCAL_MODEL_PATH=./models/Phi-3-mini-4k-instruct-q4.gguf
```

### 3. Run the Agent

**Interactive Mode:**
```bash
python main.py --mode interactive
```
Chat naturally with the agent about stock prices.

**Demo Mode (example queries):**
```bash
python main.py --mode demo
```
See pre-configured example queries and results.

## 📊 How It Works: ReAct Loop

Here's what happens when you ask: **"What was AAPL's closing price on 2024-01-15?"**

```
Step 1: THOUGHT
The agent reasons: "I need to find AAPL's stock price on 2024-01-15. 
I should use the get_stock_price tool with ticker 'AAPL' and date '2024-01-15'."

Step 2: ACTION
The agent calls a tool:
Action: get_stock_price(AAPL, 2024-01-15)

Step 3: OBSERVATION
The tool returns data:
Observation: Stock: AAPL on 2024-01-15
Open: $188.45
Close: $189.95
High: $191.45
Low: $187.23
Volume: 52,458,900

Step 4: FINAL ANSWER
The agent synthesizes the result:
Final Answer: AAPL closed at $189.95 on January 15, 2024.
```

## 🛠️ Key Implementation Details

### Regex Parsing
The agent uses regex to extract structured information from LLM output:

```python
# Parse Thought and Action
action_match = re.search(
    r"Action:\s*(\w+)\(([^)]*)\)",
    response_content,
    re.IGNORECASE
)

# Parse Final Answer
final_answer_match = re.search(
    r"Final Answer:\s*(.+?)(?:\n|$)",
    response_content,
    re.IGNORECASE | re.DOTALL
)
```

### Argument Parsing
The `_parse_args()` method handles various argument formats:
- Comma-separated: `AAPL, 2024-01-15`
- Quoted strings: `"AAPL", "2024-01-15"`
- Mixed quotes: `AAPL, '2024-01-15'`

### Error Handling
The agent gracefully handles:
- Invalid date formats → Returns helpful error message
- Non-existent tickers → Indicates market closed or no data
- Tool failures → Logs error and tries alternative approaches
- Max steps exceeded → Returns "uncompleted" message

### Telemetry
Every action is logged to JSON for analysis:
- `AGENT_START` - Agent initialization
- `LLM_RESPONSE` - Raw LLM output
- `TOOL_CALL` - Each tool invocation
- `TOOL_OBSERVATION` - Tool results
- `AGENT_END` - Final completion
- `PARSE_ERROR` - Format parsing issues

## 📈 Example Queries

The agent can handle various query types:

### Single Date Queries
- "What's the closing price of Apple on January 15, 2024?"
- "Show me Tesla's stock price on 2024-02-14"
- "Get the MSFT opening price for 2024-01-01"

### Date Range Queries
- "What was Microsoft's average stock price in January 2024?"
- "Show me Google's price trend from Jan 1 to Jan 31, 2024"
- "Calculate Amazon's percentage change from 2024-01-01 to 2024-03-31"

### Comparison Queries
- "Which was more expensive: AAPL or GOOGL on January 15, 2024?"
- "Compare prices of Tesla and Ford on 2024-02-14"
- "Show me the price difference between Meta and Amazon on 2024-01-01"

## 📊 Metrics & Monitoring

The implementation captures industry-standard metrics:

### Token Efficiency
- Count of input tokens (prompt)
- Count of output tokens (response)
- Total tokens used
- Cost calculation based on token count

### Latency
- Time to first token (TTFT)
- Total response time
- Measured per agent step
- Aggregated across full query

### Loop Count
- Number of Thought-Action cycles
- Terminated normally vs. timeout
- Average steps per query type

### Error Rates
- JSON parsing errors
- Hallucinated tool calls
- Invalid argument formats
- Failed tool executions

## 🔍 Debugging Failed Queries

Check the `logs/` directory for detailed execution traces:

```bash
# View today's logs
cat logs/2024-01-15.log | jq '.data' | grep -i "PARSE_ERROR"
```

Common issues and fixes:

### Issue: "Tool not found"
**Solution**: Check tool name is exactly as defined in the agent.

### Issue: Repeated same thought
**Solution**: Increase `max_steps` or refine system prompt.

### Issue: Invalid date format
**Solution**: Ensure dates are provided as YYYY-MM-DD.

### Issue: No data for ticker
**Solution**: Verify ticker symbol is correct and market was open on that date.

## 🎓 Learning Outcomes

By working with this agent, you'll understand:

1. **ReAct Architecture** - How agents combine reasoning and actions
2. **Tool Design** - Creating effective tool descriptions for LLMs
3. **Prompt Engineering** - Instructing LLMs to follow strict formats
4. **Error Handling** - Building resilient agent systems
5. **Observability** - Monitoring and debugging AI systems
6. **Real-world APIs** - Integrating with live data sources (yfinance)

## 🚀 Extension Ideas

### Add More Tools
```python
# Example: Technical indicators
def get_moving_average(ticker: str, days: int) -> str:
    """Calculate N-day moving average"""

def get_volatility(ticker: str, date: str) -> str:
    """Calculate stock volatility"""

def get_analyst_rating(ticker: str) -> str:
    """Fetch analyst recommendations"""
```

### Implement Guardrails
```python
# Validate before tool execution
def validate_tool_call(tool_name, args):
    # Check ticker format
    # Validate date range (not future)
    # Prevent API abuse
```

### Add Conversation Memory
```python
# Remember previous queries
class StatefulAgent(ReActAgent):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.conversation_history = []
```

## 📚 References

- **ReAct Paper**: [Reason + Act](https://arxiv.org/abs/2210.03629)
- **yfinance Documentation**: [GitHub](https://github.com/ranaroussi/yfinance)
- **OpenAI API**: [Platform](https://platform.openai.com/)
- **Structured Logging**: Industry best practice for AI observability

## 🎯 Success Criteria

Your implementation is successful when:
✅ Agent can parse and execute stock price queries  
✅ Handles date validation and format errors gracefully  
✅ Logs all actions in structured JSON format  
✅ Supports multiple tools and complex reasoning  
✅ Provides clear, actionable final answers  
✅ Can handle edge cases (holidays, invalid symbols, etc.)
