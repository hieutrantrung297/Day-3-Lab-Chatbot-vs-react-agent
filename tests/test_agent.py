"""
Test script to verify the Stock Price ReAct Agent implementation.
Run this to ensure all components are working correctly.
"""

import os
import sys
from datetime import datetime, timedelta

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.tools.stocks import get_stock_price, get_stock_price_range, compare_stock_prices
from src.telemetry.logger import logger


def test_stock_tools():
    """Test that stock tools work correctly."""
    print("\n" + "="*60)
    print("🧪 Testing Stock Price Tools")
    print("="*60)
    
    # Get a valid date in the past
    today = datetime.now()
    past_date = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    
    print(f"\n1️⃣ Testing get_stock_price() with AAPL on {past_date}")
    result1 = get_stock_price("AAPL", past_date)
    print(f"✅ Result:\n{result1}\n")
    
    print(f"2️⃣ Testing get_stock_price_range() for AAPL")
    start_date = (today - timedelta(days=30)).strftime("%Y-%m-%d")
    end_date = past_date
    result2 = get_stock_price_range("AAPL", start_date, end_date)
    print(f"✅ Result:\n{result2}\n")
    
    print(f"3️⃣ Testing compare_stock_prices() AAPL vs GOOGL on {past_date}")
    result3 = compare_stock_prices("AAPL", "GOOGL", past_date)
    print(f"✅ Result:\n{result3}\n")
    
    # Test error handling
    print("4️⃣ Testing error handling with invalid date")
    result4 = get_stock_price("AAPL", "2024-99-99")
    print(f"✅ Error handling result:\n{result4}\n")
    
    return True


def test_agent_components():
    """Test that agent components load and work correctly."""
    print("\n" + "="*60)
    print("🧪 Testing Agent Components")
    print("="*60)
    
    try:
        print("\n1️⃣ Importing ReActAgent...")
        from src.agent.agent import ReActAgent
        print("✅ ReActAgent imported successfully")
        
        print("\n2️⃣ Checking LLMProvider interface...")
        from src.core.llm_provider import LLMProvider
        print("✅ LLMProvider available")
        
        print("\n3️⃣ Testing OpenAIProvider...")
        from src.core.openai_provider import OpenAIProvider
        print("✅ OpenAIProvider available")
        
        print("\n4️⃣ Testing LocalProvider...")
        from src.core.local_provider import LocalProvider
        print("✅ LocalProvider available")
        
        print("\n5️⃣ Testing Logger...")
        from src.telemetry.logger import logger
        logger.log_event("TEST_EVENT", {"message": "Test successful"})
        print("✅ Logger working correctly")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_agent_creation():
    """Test that we can create an agent (without actually running it on LLM)."""
    print("\n" + "="*60)
    print("🧪 Testing Agent Creation")
    print("="*60)
    
    try:
        from src.agent.agent import ReActAgent
        from src.tools.stocks import get_stock_price, get_stock_price_range, compare_stock_prices
        
        # Create mock LLM provider for testing
        class MockProvider:
            def __init__(self):
                self.model_name = "mock"
            def generate(self, prompt, system_prompt=None):
                return {
                    "content": "Final Answer: Test response",
                    "usage": {"prompt_tokens": 10, "completion_tokens": 5},
                    "latency_ms": 100
                }
        
        mock_llm = MockProvider()
        
        tools = [
            {
                "name": "get_stock_price",
                "description": "Get stock price for a ticker on a date",
                "func": get_stock_price
            },
            {
                "name": "get_stock_price_range",
                "description": "Get stock price range",
                "func": get_stock_price_range
            },
            {
                "name": "compare_stock_prices",
                "description": "Compare two stocks",
                "func": compare_stock_prices
            }
        ]
        
        print("\n1️⃣ Creating ReActAgent with mock provider...")
        agent = ReActAgent(llm=mock_llm, tools=tools, max_steps=5)
        print("✅ Agent created successfully")
        
        print("\n2️⃣ Checking agent properties...")
        assert len(agent.tools) == 3, "Should have 3 tools"
        assert agent.max_steps == 5, "Should have max_steps=5"
        assert agent.llm.model_name == "mock", "Should have mock provider"
        print("✅ Agent properties correct")
        
        print("\n3️⃣ Checking system prompt generation...")
        system_prompt = agent.get_system_prompt()
        assert "get_stock_price" in system_prompt, "System prompt should mention tools"
        assert "Final Answer:" in system_prompt, "System prompt should explain format"
        print("✅ System prompt generated correctly")
        print(f"\nSystem Prompt Preview:\n{system_prompt[:200]}...\n")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_argument_parsing():
    """Test the argument parsing function."""
    print("\n" + "="*60)
    print("🧪 Testing Argument Parsing")
    print("="*60)
    
    try:
        from src.agent.agent import ReActAgent
        
        class MockProvider:
            model_name = "mock"
        
        agent = ReActAgent(llm=MockProvider(), tools=[], max_steps=1)
        
        test_cases = [
            ("AAPL, 2024-01-15", ["AAPL", "2024-01-15"]),
            ('"AAPL", "2024-01-15"', ["AAPL", "2024-01-15"]),
            ("'AAPL', '2024-01-15'", ["AAPL", "2024-01-15"]),
            ("GOOGL,AAPL,2024-01-15", ["GOOGL", "AAPL", "2024-01-15"]),
        ]
        
        for i, (input_str, expected) in enumerate(test_cases, 1):
            result = agent._parse_args(input_str)
            assert result == expected, f"Expected {expected}, got {result}"
            print(f"✅ Test {i}: '{input_str}' → {result}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def run_all_tests():
    """Run all tests and report results."""
    print("\n" + "="*70)
    print("🚀 STOCK PRICE REACT AGENT - COMPREHENSIVE TEST SUITE")
    print("="*70)
    
    results = []
    
    # Test 1: Components
    try:
        results.append(("Agent Components", test_agent_components()))
    except Exception as e:
        print(f"❌ Component test failed: {e}")
        results.append(("Agent Components", False))
    
    # Test 2: Agent Creation
    try:
        results.append(("Agent Creation", test_agent_creation()))
    except Exception as e:
        print(f"❌ Agent creation test failed: {e}")
        results.append(("Agent Creation", False))
    
    # Test 3: Argument Parsing
    try:
        results.append(("Argument Parsing", test_argument_parsing()))
    except Exception as e:
        print(f"❌ Argument parsing test failed: {e}")
        results.append(("Argument Parsing", False))
    
    # Test 4: Stock Tools
    try:
        results.append(("Stock Tools", test_stock_tools()))
    except Exception as e:
        print(f"❌ Stock tools test failed: {e}")
        results.append(("Stock Tools", False))
    
    # Print summary
    print("\n" + "="*70)
    print("📊 TEST SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Agent is ready to use.")
        print("\nNext steps:")
        print("1. Run: python main.py --mode demo")
        print("2. Try interactive mode: python main.py --mode interactive")
        print("3. Check logs/: tail -f logs/*.log")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please review the errors above.")
    
    print("="*70 + "\n")
    
    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
