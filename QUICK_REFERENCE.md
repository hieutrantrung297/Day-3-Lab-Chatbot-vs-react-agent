# Stock Price Agent - Quick Reference Card

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# 3. Run agent
python main.py --mode interactive    # Chat mode
python main.py --mode demo           # See examples
python test_agent.py                 # Verify installation
```

---

## ❓ Example Queries

### Single Date Queries
| Query | Tool Used | Example |
|-------|-----------|---------|
| "What was AAPL's closing price on 2024-01-15?" | `get_stock_price()` | Returns OHLC + Volume |
| "Show me Tesla's stock price for 2024-02-14" | `get_stock_price()` | Returns full price data |
| "What did Microsoft open at on 2024-01-01?" | `get_stock_price()` | Returns opening price |

### Date Range Queries  
| Query | Tool Used | Returns |
|-------|-----------|---------|
| "What's Apple's average price in Jan 2024?" | `get_stock_price_range()` | Avg, Min, Max, % Change |
| "Show Google's trend from 1/1 to 1/31/2024" | `get_stock_price_range()` | Statistics & change |
| "What's Amazon's price movement over Feb 2024?" | `get_stock_price_range()` | Performance data |

### Comparison Queries
| Query | Tool Used | Returns |
|-------|-----------|---------|
| "Which is more expensive: AAPL or GOOGL on 1/15/24?" | `compare_stock_prices()` | Price comparison |
| "Compare MSFT vs AMZN on 2024-02-14" | `compare_stock_prices()` | Prices + difference |

---

## 🛠️ System Prompt Elements

The agent follows this exact format:

```
Thought: <Your reasoning>
Action: tool_name(arg1, arg2, ...)
Observation: <Result from tool>
[repeat if needed]
Final Answer: <Your complete answer>
```

### Available Tools

1. **get_stock_price(ticker, date)**
   - Gets price for one day
   - Format: `get_stock_price(AAPL, 2024-01-15)`
   - Returns: Open, Close, High, Low, Volume

2. **get_stock_price_range(ticker, start_date, end_date)**
   - Gets prices for date range
   - Format: `get_stock_price_range(MSFT, 2024-01-01, 2024-01-31)`
   - Returns: Avg/Min/Max/Change

3. **compare_stock_prices(ticker1, ticker2, date)**
   - Compares two stocks
   - Format: `compare_stock_prices(AAPL, GOOGL, 2024-01-15)`
   - Returns: Both prices + difference

---

## 📝 Date Format

**ALWAYS use YYYY-MM-DD format:**
- ✅ Correct: 2024-01-15
- ✅ Correct: 2024-12-31
- ❌ Wrong: 01-15-2024
- ❌ Wrong: 2024/01/15
- ❌ Wrong: January 15, 2024

---

## 🔍 Common Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| "Tool not found" | Typo in tool name | Check capitalization |
| "Invalid date format" | Wrong date format | Use YYYY-MM-DD |
| "No data found" | Market closed that day | Try adjacent trading day |
| "API Error" | Rate limit or no connection | Check internet, wait a moment |

---

## 📊 Configuration

### `.env` File Options

```env
# LLM Provider
DEFAULT_PROVIDER=openai      # or 'local'
DEFAULT_MODEL=gpt-4o
OPENAI_API_KEY=sk-...

# Or for local model
# DEFAULT_PROVIDER=local
# LOCAL_MODEL_PATH=./models/Phi-3-mini-4k-instruct-q4.gguf

# Logging
LOG_LEVEL=INFO
```

### Agent Parameters

```python
agent = ReActAgent(
    llm=provider,      # LLM provider
    tools=tools,       # Tool definitions
    max_steps=5        # Max iterations (1-10 recommended)
)
```

---

## 📈 Understanding Agent Behavior

### What Happens Behind Scenes

```
You: "What was AAPL's price on 2024-01-15?"
     ↓
Agent thinks: "I need to fetch AAPL's stock price for that date"
     ↓
Agent calls: get_stock_price("AAPL", "2024-01-15")
     ↓
Tool returns: Stock: AAPL on 2024-01-15
              Open: $188.45
              Close: $189.95
              ...
     ↓
Agent analyzes: "The user asked for closing price"
     ↓
Agent answers: "AAPL closed at $189.95 on January 15, 2024"
```

---

## 🎯 Success Indicators

✅ Agent is working well if:
- Tools execute successfully
- JSON logs appear in `logs/` directory
- Answers are accurate and complete
- No Python errors in output

❌ Agent needs debugging if:
- "Tool not found" errors
- Infinite loops or max steps reached
- No logs being created
- Empty or vague final answers

---

## 📁 File Structure

```
Day-3-Lab-Chatbot-vs-react-agent/
├── main.py                          # Run this to use agent
├── test_agent.py                    # Verify installation
├── requirements.txt                 # Dependencies (with yfinance)
├── STOCK_AGENT_GUIDE.md            # Full documentation
├── IMPLEMENTATION_SUMMARY.md        # Technical overview
│
├── src/
│   ├── agent/
│   │   └── agent.py                # ReAct loop (COMPLETE)
│   ├── tools/
│   │   └── stocks.py               # Stock price tools
│   ├── core/
│   │   ├── llm_provider.py         # Base provider class
│   │   ├── openai_provider.py      # OpenAI integration
│   │   └── local_provider.py       # Local LLM support
│   └── telemetry/
│       └── logger.py               # Structured logging
│
├── logs/                            # Auto-created by logger
└── models/                          # For local Phi-3 model
```

---

## 🧪 Testing

Run the test suite to verify everything works:

```bash
python test_agent.py
```

Tests cover:
- ✅ Component imports
- ✅ Agent creation
- ✅ Argument parsing
- ✅ Stock tools functionality

---

## 🔗 References

- **ReAct Paper**: Reason + Act patterns
- **yfinance**: Stock data API
- **OpenAI**: GPT models
- **Python regex**: Pattern matching

---

## 💡 Pro Tips

1. **Specific Dates**: Use exact trading day dates for accurate results
2. **Ticker Symbols**: Use standard symbols (AAPL not Apple)
3. **Date Ranges**: Shorter ranges (< 3 months) for best performance
4. **Error Messages**: Read them carefully - they guide you to fixes
5. **Logs**: Check `logs/` folder to debug agent behavior

---

## 🎓 Learning Path

1. Read `STOCK_AGENT_GUIDE.md` for full understanding
2. Review `IMPLEMENTATION_SUMMARY.md` for technical details
3. Run `python test_agent.py` to verify setup
4. Try `python main.py --mode demo` to see examples
5. Use interactive mode to ask your own questions
6. Check `logs/` to see how agent reasons

---

**Need Help?** Check STOCK_AGENT_GUIDE.md → Debugging section
**All Set?** Run `python main.py --mode interactive` and start asking!
