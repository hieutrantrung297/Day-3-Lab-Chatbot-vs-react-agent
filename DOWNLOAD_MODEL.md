# 📥 Download Phi-3 Model

**Cần làm lần đầu tiên để có model**

---

## 🔽 **3 Cách Download**

### **Cách 1: Wget (Linux/Mac) - FASTEST ⚡**

```bash
# Create directory
mkdir -p models

# Download (2.2GB - takes ~5-10 min)
wget -O models/Phi-3-mini-4k-instruct-q4.gguf \
  https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf

# Verify
ls -lh models/Phi-3-mini-4k-instruct-q4.gguf
```

### **Cách 2: PowerShell (Windows)**

```powershell
# Create directory
mkdir models -ErrorAction SilentlyContinue

# Download
$url = "https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf"
$output = "models\Phi-3-mini-4k-instruct-q4.gguf"
Invoke-WebRequest -Uri $url -OutFile $output

# Verify
ls models\Phi-3-mini-4k-instruct-q4.gguf
```

### **Cách 3: Web Browser (All OS)**

1. Go to: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf
2. Find file: `Phi-3-mini-4k-instruct-q4.gguf`
3. Click **Download** button
4. Wait for download (2.2GB)
5. Create `models` folder in project root
6. Move downloaded file there

---

## ✅ **Verify Installation**

```bash
# Should show ~2.2G size
ls -lh models/Phi-3-mini-4k-instruct-q4.gguf

# On Windows:
dir models\Phi-3-mini-4k-instruct-q4.gguf
```

---

## 🚀 **Next Steps**

Once model is downloaded:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run app
streamlit run app.py

# 3. Done! 🎉
```

---

## 📊 **Download Progress Tips**

- **Speed:** Depends on internet (takes 5-30 min)
- **Size:** 2.2GB
- **Resume:** If interrupted, re-run wget (it resumes!)
- **Mirror:** If slow, try using VPN or proxy

---

## 🆘 **Troubleshooting**

| Problem | Solution |
|---------|----------|
| "Connection timeout" | Check internet, try again later |
| "Disk space error" | Need 2.5GB free disk space |
| "Permission denied" | Use `sudo` (Mac/Linux) |
| "Download incomplete" | Delete partial file & redownload |

---

## ✨ **Done!**

Model is ready. Run:
```bash
streamlit run app.py
```

Enjoy! 🎉
