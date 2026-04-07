"""
Main example showing how to use the ReAct Agent for stock price queries.
This script demonstrates the agent answering questions about stock prices.
"""

import os
import sys
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent.agent import ReActAgent
from src.core.openai_provider import OpenAIProvider
from src.core.local_provider import LocalProvider
from src.tools.stocks import get_stock_price, get_stock_price_range, compare_stock_prices
from src.telemetry.logger import logger


def get_llm_provider():
    """Initialize and return the configured LLM provider."""
    load_dotenv()
    
    provider_type = os.getenv("DEFAULT_PROVIDER", "openai").lower()
    
    if provider_type == "local":
        model_path = os.getenv("LOCAL_MODEL_PATH", "./models/Phi-3-mini-4k-instruct-q4.gguf")
        if not os.path.exists(model_path):
            print(f"❌ Error: Model file not found at {model_path}")
            print("Please download it from Hugging Face and place it in the models/ folder.")
            print("See README.md for download instructions.")
            sys.exit(1)
        return LocalProvider(model_path=model_path)
    
    elif provider_type == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("❌ Error: OPENAI_API_KEY not set in .env file")
            sys.exit(1)
        model = os.getenv("DEFAULT_MODEL", "gpt-4o")
        provider = OpenAIProvider(model_name=model, api_key=api_key)
        return provider
    
    else:
        print(f"❌ Unknown provider type: {provider_type}")
        sys.exit(1)


def create_stock_agent(llm_provider):
    """Create and return a ReAct agent configured for stock price queries."""
    
    # Define the tools available to the agent
    tools = [
        {
            "name": "get_stock_price",
            "description": "Get the stock price for a ticker on a specific date. Returns open, close, high, low prices and volume. Use format: get_stock_price(TICKER, YYYY-MM-DD)",
            "func": get_stock_price
        },
        {
            "name": "get_stock_price_range",
            "description": "Get stock price statistics for a date range. Returns average, min, max prices and percentage change. Use format: get_stock_price_range(TICKER, YYYY-MM-DD, YYYY-MM-DD)",
            "func": get_stock_price_range
        },
        {
            "name": "compare_stock_prices",
            "description": "Compare prices of two stocks on the same date. Use format: compare_stock_prices(TICKER1, TICKER2, YYYY-MM-DD)",
            "func": compare_stock_prices
        }
    ]
    
    # Create and return the agent
    agent = ReActAgent(llm=llm_provider, tools=tools, max_steps=7)
    return agent


def demonstrate_agent():
    """Run example queries to demonstrate agent capability."""
    
    print("=" * 60)
    print("🤖 ReAct Agent - Stock Price Query Demo")
    print("=" * 60)
    
    # Initialize provider and agent
    print("\n📡 Initializing LLM Provider...")
    llm_provider = get_llm_provider()
    print(f"✅ Using provider: {llm_provider.model_name}")
    
    print("\n🔧 Creating Stock Price Agent...")
    agent = create_stock_agent(llm_provider)
    print("✅ Agent created with 3 tools:")
    print("   - get_stock_price: Single date query")
    print("   - get_stock_price_range: Date range analysis")
    print("   - compare_stock_prices: Compare two stocks")
    
    # Example queries
    queries = [
        "What was the closing price of AAPL on 03-04-2026?",
        "Compare the prices of AAPL and GOOGLE on 03-04-2026?",
        # "What's the price range for MSFT from 2026-04-01 to 2026-04-06?",
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"\n{'='*60}")
        print(f"Query {i}: {query}")
        print(f"{'='*60}")
        
        try:
            answer = agent.run(query)
            print(f"\n🤖 Agent Answer:\n{answer}")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
        
        print()


def interactive_mode():
    """Run the agent in interactive mode."""
    
    print("=" * 60)
    print("🤖 ReAct Agent - Interactive Stock Price Chat")
    print("=" * 60)
    print("\nInitializing agent...")
    
    llm_provider = get_llm_provider()
    print(f"✅ Using {llm_provider.model_name} provider")
    
    agent = create_stock_agent(llm_provider)
    print("✅ Agent ready!\n")
    
    print("Ask questions about stock prices. Examples:")
    print("  - 'What was AAPL closing price on 2026-04-02?'")
    print("  - 'Show me TSLA price trend from 2026-04-01 to 2026-04-06'")
    print("  - 'Compare AAPL vs GOOGL prices on 2026-04-02'")
    print("\nType 'quit' or 'exit' to stop.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            # Xử lý Unicode an toàn cho input tiếng Việt
            try:
                user_input = user_input.encode('utf-8', 'replace').decode('utf-8', 'ignore')
            except (UnicodeEncodeError, UnicodeDecodeError):
                pass
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye! 👋")
                break
            
            if not user_input:
                continue
            
            print("\n🤔 Thinking...\n")
            answer = agent.run(user_input)
            print(f"🤖 Agent: {answer}\n")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Stock Price ReAct Agent Demo"
    )
    parser.add_argument(
        "--mode",
        choices=["demo", "interactive"],
        default="interactive",
        help="Run mode: 'demo' for example queries, 'interactive' for chat"
    )
    
    args = parser.parse_args()
    
    if args.mode == "demo":
        demonstrate_agent()
    else:
        interactive_mode()
