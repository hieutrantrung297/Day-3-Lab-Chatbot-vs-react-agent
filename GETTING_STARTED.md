# 🚀 Stock Price ReAct Agent - Quick Start

**Mục đích:** Chat-based stock price agent hỗ trợ tiếng Việt - **Dùng Local Model (Phi-3)**

---

## ⚡ **Quick Start (5 phút - Không Cần API Key!)**

### **1. Download Model (First Time Only - 2.2GB)**

**Option A: Command Line (Recommended)**
```bash
mkdir -p models
wget -O models/Phi-3-mini-4k-instruct-q4.gguf \
  https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf
```

**Option B: Web Browser**
1. Go to: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf
2. Download: `Phi-3-mini-4k-instruct-q4.gguf`
3. Create `models/` folder in project root
4. Put file there

**Option C: Using Python**
```python
from huggingface_hub import hf_hub_download
hf_hub_download(
    repo_id="microsoft/Phi-3-mini-4k-instruct-gguf",
    filename="Phi-3-mini-4k-instruct-q4.gguf",
    local_dir="./models"
)
```

### **2. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **3. Run**
```bash
# Web UI (Best Experience) ⭐
streamlit run app.py

# Or CLI
python main.py
```

### **4. Access**
- **Web UI:** http://localhost:8501 (Automatically opens)
- **CLI:** Terminal interface

---

## 📁 **Project Structure**

```
.
├── app.py                         # Streamlit Web UI ⭐
├── main.py                        # CLI Interface  
├── models/                        # Local model folder
│   └── Phi-3-mini-4k-instruct-q4.gguf  (Download & place here)
├── requirements.txt               # Dependencies (with llama-cpp)
├── .env.example                   # Config (already set to local!)
├── src/                           # Agent code
│   ├── agent/agent.py            # ReAct Agent
│   ├── core/local_provider.py    # Phi-3 runner
│   └── tools/stocks.py           # Stock tools
├── tests/                         # Unit tests
├── logs/                          # Auto-created logs
├── GETTING_STARTED.md             # 👈 You are here
├── STREAMLIT_DEPLOY.md            # Deploy guide
├── UNICODE_HOTFIX.md              # Vietnamese support
├── README.md                      # Overview
└── STOCK_AGENT_GUIDE.md           # Agent details
```

---

## 🎯 **Features**

✅ **Local LLM** - Phi-3 on your CPU (No API key!)  
✅ **English + Vietnamese** - Full multilingual support 🇻🇳  
✅ **3 Stock Tools:**
- Get price on specific date
- Price range analysis
- Compare two stocks

✅ **ReAct Agent** - Thought → Action → Observation  
✅ **Real-time Data** - Live stock prices via yfinance  
✅ **Web UI** - Beautiful Streamlit interface  

---

## 📝 **Example Queries**

### **English:**
```
What was AAPL closing price on 03-04-2026?
Compare AAPL vs GOOGLE on 03-04-2026
Show me MSFT price range from 04-01 to 04-06
```

### **Vietnamese (Tiếng Việt):**
```
Giá đóng cửa của AAPL hôm 03-04-2026 là bao nhiêu?
So sánh giá AAPL và GOOGLE hôm 03-04-2026
Hãy cho tôi thấy biến động giá MSFT từ 04-01 đến 04-06
```

---

## 🖥️ **Local Model Details**

### **Machine Requirements:**
- **CPU:** 2+ cores recommended
- **RAM:** 4GB minimum, 8GB ideal
- **Disk:** 2.5GB free (for model)
- **OS:** Windows, Mac, Linux supported

### **Performance:**
- **First run:** 10-20 seconds (model loading)
- **Subsequent:** 5-15 seconds per query
- **CPU Usage:** ~80-100% during processing (normal)

### **Verify Model Installed:**
```bash
ls -lh models/Phi-3-mini-4k-instruct-q4.gguf
# Should show: ~2.2G file
```

---

## ⚙️ **Configuration (Already Set!)**

Check `.env.example`:
```
DEFAULT_PROVIDER=local
LOCAL_MODEL_PATH=./models/Phi-3-mini-4k-instruct-q4.gguf
```

✅ **Already configured - NO changes needed!**

---

## 📊 **Testing & Validation**

```bash
# Run tests
pytest tests/ -v

# Demo mode (predefined queries)
python main.py --mode demo

# Interactive CLI
python main.py --mode interactive

# Streamlit Web UI
streamlit run app.py
```

---

## 🆘 **Troubleshooting**

| Problem | Solution |
|---------|----------|
| "Model file not found" | Download to `./models/` folder |
| "Out of memory" | Reduce `max_steps` in agent.py (7→3) |
| "Very slow" | Normal first run (loading model). Close other apps |
| "Vietnamese broken" | Terminal/IDE must support UTF-8 |
| "llama-cpp not found" | Run `pip install llama-cpp-python --force-reinstall` |

**Install llama-cpp properly:**
```bash
pip install llama-cpp-python --force-reinstall --no-cache-dir
```

---

## 🚀 **Performance Optimization**

Don't have much RAM? Here are tips:

```python
# In agent.py or app.py:
# Option 1: Reduce max_steps
agent = ReActAgent(llm=provider, tools=tools, max_steps=3)

# Option 2: Use quantized model (already using q4!)

# Option 3: Increase token timeout
agent.max_steps = 3  # Fewer reasoning steps
```

---

## 📚 **Documentation**

- `README.md` - Full project overview
- `STOCK_AGENT_GUIDE.md` - How agent works
- `UNICODE_HOTFIX.md` - Vietnamese language support
- `STREAMLIT_DEPLOY.md` - Deploy to cloud later

---

## ✅ **What You Need**

| Item | Status |
|------|--------|
| Python 3.9+ | ✅ Need |
| API Key | ❌ **NOT needed!** |
| Internet | ✅ One-time for model download |
| 4GB RAM | ✅ Recommended |
| 2.2GB Disk | ✅ For model |

---

## 🎉 **Complete Setup Flow**

```bash
# 1. Download model (2-5 min depending on internet)
mkdir -p models
wget -O models/Phi-3-mini-4k-instruct-q4.gguf \
  https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf

# 2. Install packages (1 min)
pip install -r requirements.txt

# 3. Copy config (already correct, just verify)
cp .env.example .env

# 4. Run! (automatically opens browser)
streamlit run app.py
```

**Total time: ~5-10 minutes (first time)**

---

## 💡 **Pro Tips**

✅ Keep model in `./models/` folder for fast loading  
✅ Use SSD if possible (faster model loading)  
✅ Close background apps to free RAM  
✅ First query is slowest (model loading). Subsequent queries faster  
✅ Chat history saved during session (cleared on refresh)

---

## 🌐 **Later: Deploy to Cloud**

Want to share with friends? See `STREAMLIT_DEPLOY.md` for:
- Deploy to Streamlit Cloud (free)
- Share live link with others
- No need for friends to download model!

---

## 🎊 **Ready to Go!**

```bash
# Everything ready - just run:
streamlit run app.py
```

**Browser opens automatically → Start chatting! 🚀**

No API keys needed. Pure local AI! 🎉

---

**Questions? Check `STOCK_AGENT_GUIDE.md` for how agent works!**
