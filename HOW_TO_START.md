# ⚡ Quick Start Guide

Get the Food Recognition App running in 5 minutes!

## 🎯 Quick Setup (3 Steps)

### 1️⃣ Create Virtual Environment

**Windows:**
```bash
cd food-recognition-app
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
cd food-recognition-app
python3 -m venv venv
source venv/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

⏱️ This takes 5-10 minutes (downloads ~3GB)

### 3️⃣ Run the App

```bash
streamlit run app.py
```

🎉 App opens at: **http://localhost:8501**

---

## 📱 Using the App

1. **Upload** a food image (JPG/PNG)
2. **Click** "🔍 Analyze Food"
3. **View** nutrition info and recipes!

---

## 🚀 First Run

**First time only**: App downloads AI models (~15GB)
- CLIP model: ~2 minutes
- LLaVA model: ~10 minutes

Models are cached - subsequent runs are instant!

---

## 🛑 Stop the App

Press `Ctrl+C` in terminal

---

## ❓ Common Issues

### "Module not found"
```bash
# Make sure virtual environment is activated
# You should see (venv) in your prompt
pip install -r requirements.txt
```

### "Port already in use"
```bash
streamlit run app.py --server.port=8502
```

### "Out of memory"
- Close other applications
- App will use CPU automatically if no GPU
- First run needs 8GB+ RAM

---

## 📚 More Information

- **Full Setup Guide**: See `SETUP_GUIDE.md`
- **Project Details**: See `PROJECT_OVERVIEW.md`
- **Deployment**: See `README.md`

---

## 🎓 What You Built

A **multimodal AI system** using:
- 🔍 **CLIP**: Vision-language model for food recognition
- 🧠 **LLaVA**: Multimodal LLM for nutrition analysis
- 🎨 **Streamlit**: Beautiful web interface

**50+ food categories** | **Real-time analysis** | **Recipe generation**

---

**Need Help?** Check `SETUP_GUIDE.md` for detailed troubleshooting!
