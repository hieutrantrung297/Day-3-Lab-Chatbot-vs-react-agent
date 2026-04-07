# 📈 Stock Price ReAct Agent - Local AI Edition

A sophisticated **ReAct Agent** for stock price queries with beautiful Streamlit UI, fully powered by **local Phi-3 model** (no cloud API needed!)

---

## 🚀 **Quick Start (5 minutes!)**

### **1. Download Phi-3 Model** (2.2GB)
```bash
mkdir -p models
wget -O models/Phi-3-mini-4k-instruct-q4.gguf \
  https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf
```

See: [DOWNLOAD_MODEL.md](DOWNLOAD_MODEL.md) for more options

### **2. Install & Run**
```bash
# Install dependencies
pip install -r requirements.txt

# Copy config (already set to local!)
cp .env.example .env

# Run Streamlit UI
streamlit run app.py
```

**That's it! Browser opens automatically!**

---

## ✨ **Features**

✅ **Local LLM** - Phi-3 on your CPU (No API keys!)  
✅ **Beautiful Web UI** - Streamlit interface  
✅ **English + Vietnamese** - Full multilingual support 🇻🇳  
✅ **3 Stock Tools:**
- Get price on specific date
- Price range analysis
- Compare two stocks

✅ **ReAct Agent** - Real reasoning loop  
✅ **Real-time Data** - Live market prices  
✅ **Unicode Safe** - Vietnamese input works perfectly  

---

## 📋 **What's Inside**

| File | Purpose |
|------|---------|
| `app.py` | 🌐 Streamlit Web UI (Main!) |
| `main.py` | 💻 CLI interface |
| `src/agent/agent.py` | 🤖 ReAct Agent logic |
| `src/tools/stocks.py` | 📊 Stock price tools |
| `models/` | 📁 Local Phi-3 model (download here) |
| `GETTING_STARTED.md` | 📖 Complete setup guide |
| `DOWNLOAD_MODEL.md` | 📥 Model download instructions |

---

## 🎯 **Use Cases**

Ask the agent questions like:
- *"What was AAPL closing price on 03-04-2026?"*
- *"Compare AAPL vs GOOGLE on 03-04-2026"*
- *"Hãy cho tôi biết giá MSFT"* (Vietnamese) 🇻🇳
- *"So sánh giá hai cổ phiếu này..."* (Vietnamese)

The agent uses **ReAct pattern** to reason, plan, and execute actions!

---

## 📊 **Architecture**

```
User Query (English/Vietnamese)
    ↓
[Streamlit UI] Beautiful interface
    ↓
[ReAct Agent] Thought-Action-Observation loop
    ↓
[Phi-3 Local Model] Running on your CPU
    ↓
[Stock Tools] Get real market data
    ↓
Answer with reasoning shown
```

---

## 🖥️ **Requirements**

- **Python:** 3.9+
- **RAM:** 4GB minimum (8GB ideal)
- **CPU:** Any modern processor
- **Disk:** 2.5GB (for model)
- **API Keys:** ✅ NONE NEEDED!

---

## 📚 **Documentation**

- **Getting Started:** See [GETTING_STARTED.md](GETTING_STARTED.md)
- **Download Model:** See [DOWNLOAD_MODEL.md](DOWNLOAD_MODEL.md)
- **Deploy to Cloud:** See [STREAMLIT_DEPLOY.md](STREAMLIT_DEPLOY.md)
- **Agent Details:** See [STOCK_AGENT_GUIDE.md](STOCK_AGENT_GUIDE.md)
- **Unicode/Vietnamese:** See [UNICODE_HOTFIX.md](UNICODE_HOTFIX.md)

---

## 🚀 **Running**

```bash
# Web UI (Best)
streamlit run app.py

# CLI
python main.py --mode interactive

# Demo mode
python main.py --mode demo
```

---

## 🎓 **What You'll Learn**

1. **ReAct Pattern** - How agents reason step-by-step
2. **Local LLMs** - Run AI models on your computer
3. **Tool Calling** - Agents using external tools
4. **Multilingual AI** - Supporting multiple languages
5. **Production UI** - Build with Streamlit

---

## 🔧 **Customization**

Want to add more tools? Edit `src/tools/stocks.py` and update `create_stock_agent()` in `app.py`!

Example:
```python
tools = [
    {"name": "your_tool", "description": "...", "func": your_function},
    # Add more here!
]
```

---

## 📈 **Performance**

- **First query:** ~10-20 seconds (model loading)
- **Subsequent:** ~5-15 seconds
- **CPU Usage:** Normal (80-100% during thinking)
- **Memory:** ~2-3GB during operation

---

## 🌐 **Deploy to Cloud**

Ready to share? See [STREAMLIT_DEPLOY.md](STREAMLIT_DEPLOY.md)

One-click deploy to Streamlit Cloud for free! 🎉

---

## 🆘 **Troubleshooting**

| Issue | Solution |
|-------|----------|
| "Model not found" | Download to `./models/` |
| "Out of memory" | Reduce `max_steps` in agent |
| "Very slow" | Expected first run. Subsequent faster |
| "Vietnamese broken" | Check terminal UTF-8 support |

---

## 📝 **License & Credits**

- **Phi-3 Model:** Microsoft
- **Framework:** Streamlit, yfinance
- **Pattern:** ReAct (Thought-Action-Observation)

---

## 🎉 **Ready?**

```bash
streamlit run app.py
```

Enjoy your AI stock advisor! 🚀

## 🎯 Lab Objectives

1.  **Baseline Chatbot**: Observe the limitations of a standard LLM when faced with multi-step reasoning.
2.  **ReAct Loop**: Implement the `Thought-Action-Observation` cycle in `src/agent/agent.py`.
3.  **Provider Switching**: Swap between OpenAI and Gemini seamlessly using the `LLMProvider` interface.
4.  **Failure Analysis**: Use the structured logs in `logs/` to identify why the agent fails (hallucinations, parsing errors).
5.  **Grading & Bonus**: Follow the [SCORING.md](file:///Users/tindt/personal/ai-thuc-chien/day03-lab-agent/SCORING.md) to maximize your points and explore bonus metrics.

## 🛠️ How to Use This Baseline
The code is designed as a **Production Prototype**. It includes:
- **Telemetry**: Every action is logged in JSON format for later analysis.
- **Robust Provider Pattern**: Easily extendable to any LLM API.
- **Clean Skeletons**: Focus on the logic that matters—the agent's reasoning process.

---

*Happy Coding! Let's build agents that actually work.*
