# 🚀 Deploy Streamlit App on Streamlit Cloud

**Thời gian: 10 phút | Độ khó: Rất dễ | Chi phí: FREE**

---

## 📋 **Quick Checklist**

- [ ] Model downloaded to `./models/` folder
- [ ] Code ready (`app.py`)
- [ ] `requirements.txt` has streamlit + llama-cpp
- [ ] GitHub repo created & pushed
- [ ] Streamlit Cloud account (free)

---

## ⚠️ **Important Note for Local Model**

**Streamlit Cloud has limits for local models:**

| Aspect | Note |
|--------|------|
| Model Size | 2.2GB model file = large upload |
| Cold Start | First query may timeout (>3min) |
| Compute | Limited resources on free tier |
| **Recommendation** | ✅ Better to use on Streamlit Cloud |

**For Streamlit Cloud deployment with local model:**
- Host needs 4GB+ RAM
- Paid tier recommended (starts ~$7/month)
- Or upload model to Hugging Face Hub

---

## 🎯 **3 Bước Deploy**

### **Bước 1: Push Code to GitHub**
```bash
# 1. Initialize git (if not done)
git init

# 2. Add files
git add .
git commit -m "Add Stock Price ReAct Agent with Streamlit UI (Local Model)"

# 3. Create GitHub repo at https://github.com/new
# Then push:
git remote add origin https://github.com/YOUR_USERNAME/stock-agent.git
git branch -M main
git push -u origin main
```

**⚠️ Model file (.gguf) will be large! Consider .gitignore:**
```bash
# In .gitignore
models/*.gguf
models/*.bin
```

Then model will be downloaded on Streamlit Cloud during first run.

### **Bước 2: Sign Up to Streamlit Cloud**
- Go to: https://streamlit.io/cloud
- Click **Sign in with GitHub**
- Authorize access

### **Bước 3: Deploy in 1 Click**
1. In Streamlit Cloud dashboard, click **New app**
2. Select:
   - **Repository:** your-repo (stock-agent)
   - **Branch:** main
   - **File:** app.py
3. Click **Deploy** ✅

---

## 🛠️ **For Local Model on Streamlit Cloud**

If you want the model included:

**Option A: Upload to .gitignore (Recommended)**
```bash
# Don't push model to GitHub
echo "models/*.gguf" >> .gitignore
git push

# Streamlit Cloud will auto-download on first run
# (slower first time, then cached)
```

**Option B: Streamlit Secrets for HF Token**
```
# In Streamlit Cloud → Settings → Secrets:
HF_TOKEN=your_huggingface_token
```

Then code downloads model automatically.

---

## ✅ **Done!**

Your app is live at:
```
https://stock-agent.streamlit.app
```

(first run may take 2-3 min due to model download)

---

## 📝 **Local Testing First (Required)**

Before deploying to cloud:
```bash
# Make sure it works locally
pip install -r requirements.txt
mkdir -p models
# Download model to ./models/

streamlit run app.py
```

Visit: http://localhost:8501

✅ Everything working? Now safe to deploy!

---

## 🆘 **Troubleshooting**

| Problem | Solution |
|---------|----------|
| "Model download timeout" | Increase Streamlit timeout or use .gitignore approach |
| "Out of memory" | Upgrade to paid tier or reduce max_steps |
| "First run slow" | Normal - model is being loaded. Cache works after |
| "Module not found" | Add to `requirements.txt` |
| "Vietnamese broken" | Check Streamlit Cloud encoding (usually fine) |

---

## 💡 **Features on Cloud**

✅ English queries  
✅ Vietnamese queries (Tiếng Việt)  
✅ Real-time stock data  
✅ Chat history  
✅ Quick example buttons  
✅ Local LLM (Phi-3) running in cloud

---

## 🌐 **Share Link**

Your app is public! Share this link:
```
https://stock-agent.streamlit.app
```

Friends don't need to:
- Install Python
- Download model
- Setup API keys
- Install anything!

They just click the link! 🎉

---

**Ready? Go deploy! 🚀**

