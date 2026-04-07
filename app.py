"""
Streamlit Web UI for Stock Price ReAct Agent
Run with: streamlit run app.py
"""

import streamlit as st
import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agent.agent import ReActAgent
from src.core.openai_provider import OpenAIProvider
from src.core.local_provider import LocalProvider
from src.tools.stocks import get_stock_price, get_stock_price_range, compare_stock_prices

# Load environment
load_dotenv()

# Page config
st.set_page_config(
    page_title="📈 Stock Price Agent",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Info banner for local model
st.info("🚀 **Using Local Model (Phi-3)** - No API keys needed!")

# Initialize agent (cached)
@st.cache_resource
def init_agent():
    """Initialize the ReAct Agent with tools."""
    provider_type = os.getenv("DEFAULT_PROVIDER", "openai").lower()
    
    if provider_type == "local":
        model_path = os.getenv("LOCAL_MODEL_PATH", "./models/Phi-3-mini-4k-instruct-q4.gguf")
        if not os.path.exists(model_path):
            st.error(f"❌ Model file not found at {model_path}")
            st.stop()
        llm_provider = LocalProvider(model_path=model_path)
    else:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            st.error("❌ OPENAI_API_KEY not set in .env file")
            st.stop()
        model = os.getenv("DEFAULT_MODEL", "gpt-4o")
        llm_provider = OpenAIProvider(model_name=model, api_key=api_key)
    
    # Define tools
    tools = [
        {
            "name": "get_stock_price",
            "description": "Get the stock price for a ticker on a specific date. Returns open, close, high, low prices and volume.",
            "func": get_stock_price
        },
        {
            "name": "get_stock_price_range",
            "description": "Get stock price statistics for a date range. Returns average, min, max prices and percentage change.",
            "func": get_stock_price_range
        },
        {
            "name": "compare_stock_prices",
            "description": "Compare prices of two stocks on the same date.",
            "func": compare_stock_prices
        }
    ]
    
    return ReActAgent(llm=llm_provider, tools=tools, max_steps=7)

# Main app
def main():
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("📈 Stock Price ReAct Agent")
        st.markdown("Ask me anything about stock prices using natural language! Supports English and Vietnamese 🇻🇳")
    
    with col2:
        provider_type = os.getenv("DEFAULT_PROVIDER", "openai").lower()
        model = os.getenv("DEFAULT_MODEL", "gpt-4o")
        with st.expander("⚙️ Config"):
            st.write(f"**Provider:** {provider_type}")
            st.write(f"**Model:** {model}")
    
    # Initialize agent
    try:
        agent = init_agent()
    except Exception as e:
        st.error(f"Failed to initialize agent: {str(e)}")
        return
    
    # Session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            if "trace" in message:
                with st.expander("🔍 Xem quá trình suy luận (Agent Workflow)"):
                    for step in message["trace"]:
                        st.markdown(f"**Bước {step['step']}:**")
                        st.info(f"💭 **Thought:** {step.get('thought', '...')}")
                        if "action" in step:
                            st.warning(f"🛠️ **Action:** `{step['action']}`")
                        if "observation" in step:
                            st.success(f"👁️ **Observation:** {step['observation']}")
                        st.divider()
            st.markdown(message["content"])
    
    # User input
    user_input = st.chat_input("Ask about stock prices... (supports English & Vietnamese)")
    
    if user_input:
        # Add user message to history
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "avatar": "👤"
        })
        
        # Display user message
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_input)
        
        # Get agent response
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("🤔 Thinking..."):
                try:
                    if st.session_state.get("bot_mode") == "Baseline":
                        res = agent.llm.generate(user_input, system_prompt="You are a stock market assistant that answers questions about stock prices.")
                        response_text = res.get("content", "Error: No response")
                        st.markdown(response_text)
                        
                        # Add to history
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": response_text,
                            "avatar": "🤖"
                        })
                    else:
                        result = agent.run(user_input)
                        response_text = result["answer"]
                        trace = result["trace"]
                        
                        # Display trace in an expander
                        with st.expander("🔍 Xem quá trình suy luận (Agent Workflow)"):
                            for step in trace:
                                st.markdown(f"**Bước {step['step']}:**")
                                st.info(f"💭 **Thought:** {step.get('thought', '...')}")
                                if "action" in step:
                                    st.warning(f"🛠️ **Action:** `{step['action']}`")
                                if "observation" in step:
                                    st.success(f"👁️ **Observation:** {step['observation']}")
                                if "answer" in step:
                                    st.success(f"✅ **Final Answer Reach**")
                                st.divider()
                        
                        st.markdown(response_text)
                        
                        # Add to history (including trace for visualization in history)
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": response_text,
                            "trace": trace,
                            "avatar": "🤖"
                        })
                except Exception as e:
                    error_msg = f"❌ Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_msg,
                        "avatar": "🤖"
                    })

# Sidebar
def sidebar():
    with st.sidebar:
        st.header("🤖 Select Mode")
        st.radio(
            "Choose Chatbot Mode:",
            ["Agent", "Baseline"],
            key="bot_mode",
            help="Agent uses tools to get real-time info. Baseline just uses the bare LLM without tools."
        )
        st.divider()

        st.header("💡 Quick Examples")
        
        example_queries = [
            ("What was AAPL closing price on 03-04-2026?", "📊"),
            ("Compare AAPL vs GOOGLE on 03-04-2026", "⚖️"),
            ("Price range for MSFT from 04-01 to 04-06?", "📈"),
            ("AAPL giá bao nhiêu hôm 03-04-2026?", "🇻🇳"),
            ("So sánh AAPL với GOOGLE hôm 03-04?", "🇻🇳"),
        ]
        
        st.markdown("**English Examples:**")
        for query, emoji in example_queries[:3]:
            if st.button(f"{emoji} {query[:40]}...", key=query):
                st.session_state.messages.append({
                    "role": "user",
                    "content": query,
                    "avatar": "👤"
                })
                
                agent = init_agent()
                if st.session_state.get("bot_mode") == "Baseline":
                    res = agent.llm.generate(query, system_prompt="You are a stock market assistant that answers questions about stock prices.")
                    response_text = res.get("content", "Error: No response")
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response_text,
                        "avatar": "🤖"
                    })
                else:
                    result = agent.run(query)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": result["answer"],
                        "trace": result["trace"],
                        "avatar": "🤖"
                    })
                st.rerun()
        
        st.divider()
        st.markdown("**Vietnamese Examples (Ví dụ Tiếng Việt):**")
        for query, emoji in example_queries[3:]:
            if st.button(f"{emoji} {query[:40]}...", key=query):
                st.session_state.messages.append({
                    "role": "user",
                    "content": query,
                    "avatar": "👤"
                })
                
                agent = init_agent()
                if st.session_state.get("bot_mode") == "Baseline":
                    res = agent.llm.generate(query, system_prompt="You are a stock market assistant that answers questions about stock prices.")
                    response_text = res.get("content", "Error: No response")
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response_text,
                        "avatar": "🤖"
                    })
                else:
                    result = agent.run(query)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": result["answer"],
                        "trace": result["trace"],
                        "avatar": "🤖"
                    })
                st.rerun()
        
        st.divider()
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
        
        # Info
        st.markdown("---")
        st.markdown("""
        ### 📌 Features
        - **3 Stock Tools:** Single price, range analysis, comparison
        - **Multi-language:** English + Vietnamese 🇻🇳
        - **Real-time Data:** Uses yfinance for live stock data
        - **ReAct Loop:** Thought-Action-Observation reasoning
        
        ### 🛠️ Tech Stack
        - **Agent:** ReAct Pattern
        - **LLM:** Phi-3 (Local - No API needed!)
        - **UI:** Streamlit
        - **Data:** yfinance
        
        ### 💻 Model Info
        - **Model:** Phi-3-mini-4k-instruct
        - **Size:** 2.2GB (quantized)
        - **Speed:** ~5-15s per query
        - **Cost:** FREE (local CPU)
        """)

if __name__ == "__main__":
    sidebar()
    main()
