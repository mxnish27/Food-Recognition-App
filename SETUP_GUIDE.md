# 🚀 Setup & Deployment Guide

Complete guide to setting up and deploying the AI Food Recognition & Nutrition Analyzer application.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Running Locally](#running-locally)
4. [Deployment Options](#deployment-options)
5. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements

**Minimum:**
- Python 3.8 or higher
- 8GB RAM
- 20GB free disk space
- Internet connection (for initial setup)

**Recommended:**
- Python 3.10+
- 16GB RAM
- NVIDIA GPU with 8GB+ VRAM
- 30GB free SSD space

### Software Dependencies

- Python 3.8+
- pip (Python package manager)
- Git (optional, for cloning)

### Check Your Python Version

```bash
python --version
```

Should output: `Python 3.8.x` or higher

---

## Installation

### Step 1: Get the Project

**Option A: Download ZIP**
1. Download the project folder
2. Extract to your desired location

**Option B: Clone with Git**
```bash
git clone <repository-url>
cd food-recognition-app
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
# Navigate to project directory
cd food-recognition-app

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

**Linux/Mac:**
```bash
# Navigate to project directory
cd food-recognition-app

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt
```

**Note:** This will download approximately:
- PyTorch: ~2GB
- Transformers: ~500MB
- Other dependencies: ~500MB

**First run will also download models:**
- CLIP model: ~1.7GB
- LLaVA model: ~13GB (optional, has fallback)

Total download: **~15-18GB**

### Step 4: Verify Installation

```bash
python -c "import torch; import transformers; import streamlit; print('All packages installed successfully!')"
```

---

## Running Locally

### Start the Application

```bash
streamlit run app.py
```

**Expected Output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

### Access the Application

1. Open your browser
2. Navigate to `http://localhost:8501`
3. The app should load automatically

### First Run

On first run, the application will:
1. Download CLIP model (~1.7GB) - takes 2-5 minutes
2. Download LLaVA model (~13GB) - takes 5-15 minutes
3. Load models into memory - takes 30-60 seconds

**Progress will be shown in the terminal and app sidebar.**

### Using the Application

1. **Upload Image**: Click "Browse files" and select a food photo
2. **Analyze**: Click "🔍 Analyze Food" button
3. **View Results**: 
   - Food predictions with confidence scores
   - Nutritional information
   - Recipe suggestions

### Stop the Application

Press `Ctrl+C` in the terminal to stop the server.

---

## Deployment Options

### Option 1: Streamlit Cloud (Free)

**Best for:** Demos, portfolios, sharing with friends

**Steps:**

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Connect your GitHub repository
   - Select `app.py` as main file
   - Click "Deploy"

3. **Configuration**
   - Streamlit Cloud will automatically detect `requirements.txt`
   - App will be available at `https://your-app-name.streamlit.app`

**Limitations:**
- 1GB RAM limit (may need to use CPU-only mode)
- Public by default
- Limited to 3 apps on free tier

### Option 2: Hugging Face Spaces

**Best for:** ML community, model showcases

**Steps:**

1. **Create Space**
   - Go to [huggingface.co/spaces](https://huggingface.co/spaces)
   - Click "Create new Space"
   - Choose Streamlit SDK
   - Name your space

2. **Upload Files**
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   cd YOUR_SPACE_NAME
   
   # Copy your files
   cp -r /path/to/food-recognition-app/* .
   
   # Commit and push
   git add .
   git commit -m "Add food recognition app"
   git push
   ```

3. **Configure**
   - Space will auto-deploy
   - Available at `https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`

**Benefits:**
- GPU available (paid tier)
- ML-focused community
- Easy model integration

### Option 3: Docker Deployment

**Best for:** Production, cloud platforms (AWS, GCP, Azure)

**Steps:**

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.10-slim

   WORKDIR /app

   # Install system dependencies
   RUN apt-get update && apt-get install -y \
       git \
       && rm -rf /var/lib/apt/lists/*

   # Copy requirements and install
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt

   # Copy application files
   COPY . .

   # Expose Streamlit port
   EXPOSE 8501

   # Health check
   HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

   # Run the application
   CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```

2. **Build Docker Image**
   ```bash
   docker build -t food-recognition-app .
   ```

3. **Run Container**
   ```bash
   docker run -p 8501:8501 food-recognition-app
   ```

4. **With GPU Support**
   ```bash
   docker run --gpus all -p 8501:8501 food-recognition-app
   ```

### Option 4: AWS EC2

**Best for:** Full control, production workloads

**Steps:**

1. **Launch EC2 Instance**
   - Choose Ubuntu 22.04 LTS
   - Instance type: t3.large (minimum) or g4dn.xlarge (with GPU)
   - Storage: 30GB+
   - Security group: Allow port 8501

2. **Connect and Setup**
   ```bash
   # SSH into instance
   ssh -i your-key.pem ubuntu@your-instance-ip

   # Update system
   sudo apt update && sudo apt upgrade -y

   # Install Python
   sudo apt install python3-pip python3-venv -y

   # Clone/upload your project
   git clone <your-repo>
   cd food-recognition-app

   # Setup virtual environment
   python3 -m venv venv
   source venv/bin/activate

   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Run with Screen (keeps running after logout)**
   ```bash
   screen -S food-app
   streamlit run app.py --server.port=8501 --server.address=0.0.0.0
   # Press Ctrl+A then D to detach
   ```

4. **Access Application**
   - Open browser to `http://your-instance-ip:8501`

5. **Setup Domain (Optional)**
   - Use Route 53 or your DNS provider
   - Point domain to EC2 IP
   - Setup HTTPS with Let's Encrypt

### Option 5: Heroku

**Best for:** Quick deployment, automatic scaling

**Steps:**

1. **Create Procfile**
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. **Create runtime.txt**
   ```
   python-3.10.12
   ```

3. **Deploy**
   ```bash
   # Install Heroku CLI
   # Login
   heroku login

   # Create app
   heroku create your-app-name

   # Deploy
   git push heroku main

   # Open app
   heroku open
   ```

**Note:** Heroku free tier has been discontinued. Paid plans start at $7/month.

---

## Troubleshooting

### Issue: Models Not Loading

**Symptoms:**
```
Error: Out of memory
```

**Solutions:**

1. **Use CPU Mode**
   - Models will automatically use CPU if no GPU detected
   - Slower but works with less RAM

2. **Reduce Model Size**
   - Edit `src/vision_model.py`:
   ```python
   model_name="openai/clip-vit-base-patch32"  # Smaller model
   ```

3. **Disable LLaVA**
   - Comment out LLaVA initialization in `src/multimodal_llm.py`
   - App will use rule-based fallback

### Issue: Slow Performance

**Symptoms:**
- Analysis takes 30+ seconds
- App feels sluggish

**Solutions:**

1. **Use GPU**
   - Install CUDA toolkit
   - Verify GPU with: `python -c "import torch; print(torch.cuda.is_available())"`

2. **Reduce Image Size**
   - Resize images before upload
   - Use JPEG instead of PNG

3. **Close Other Applications**
   - Free up RAM and CPU

### Issue: Port Already in Use

**Symptoms:**
```
Error: Address already in use
```

**Solutions:**

1. **Use Different Port**
   ```bash
   streamlit run app.py --server.port=8502
   ```

2. **Kill Existing Process**
   ```bash
   # Windows
   netstat -ano | findstr :8501
   taskkill /PID <PID> /F

   # Linux/Mac
   lsof -ti:8501 | xargs kill -9
   ```

### Issue: Import Errors

**Symptoms:**
```
ModuleNotFoundError: No module named 'transformers'
```

**Solutions:**

1. **Verify Virtual Environment**
   ```bash
   # Check if activated (should see (venv) in prompt)
   which python  # Should point to venv/bin/python
   ```

2. **Reinstall Dependencies**
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```

3. **Check Python Version**
   ```bash
   python --version  # Should be 3.8+
   ```

### Issue: CUDA Out of Memory

**Symptoms:**
```
RuntimeError: CUDA out of memory
```

**Solutions:**

1. **Reduce Batch Size** (not applicable here, single image)

2. **Use Smaller Model**
   - Switch to base CLIP model

3. **Clear GPU Cache**
   ```python
   import torch
   torch.cuda.empty_cache()
   ```

4. **Use CPU Instead**
   - Set environment variable:
   ```bash
   export CUDA_VISIBLE_DEVICES=""
   ```

### Issue: Download Failures

**Symptoms:**
```
Error downloading model from Hugging Face
```

**Solutions:**

1. **Check Internet Connection**

2. **Use Mirror**
   ```bash
   export HF_ENDPOINT=https://hf-mirror.com
   ```

3. **Manual Download**
   - Download models from Hugging Face website
   - Place in `~/.cache/huggingface/hub/`

### Issue: Streamlit Not Found

**Symptoms:**
```
streamlit: command not found
```

**Solutions:**

1. **Activate Virtual Environment**
   ```bash
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

2. **Install Streamlit**
   ```bash
   pip install streamlit
   ```

3. **Use Full Path**
   ```bash
   python -m streamlit run app.py
   ```

---

## Performance Optimization

### For CPU Users

1. **Use Smaller Models**
2. **Reduce Image Resolution**
3. **Disable LLaVA** (use rule-based fallback)
4. **Close Background Apps**

### For GPU Users

1. **Update CUDA Drivers**
2. **Use Mixed Precision** (FP16)
3. **Enable TensorFloat-32**
4. **Monitor GPU Usage**: `nvidia-smi`

### General Tips

1. **Use SSD** for faster model loading
2. **Increase RAM** if possible
3. **Use Wired Internet** for initial downloads
4. **Cache Models** locally after first download

---

## Getting Help

### Resources

- **Documentation**: See `PROJECT_OVERVIEW.md`
- **README**: See `README.md`
- **Issues**: Check GitHub issues
- **Community**: Streamlit forum, Hugging Face discussions

### Debug Mode

Run with debug logging:
```bash
streamlit run app.py --logger.level=debug
```

### System Information

Check your setup:
```bash
python -c "
import sys
import torch
import transformers
import streamlit

print(f'Python: {sys.version}')
print(f'PyTorch: {torch.__version__}')
print(f'Transformers: {transformers.__version__}')
print(f'Streamlit: {streamlit.__version__}')
print(f'CUDA Available: {torch.cuda.is_available()}')
if torch.cuda.is_available():
    print(f'CUDA Version: {torch.version.cuda}')
    print(f'GPU: {torch.cuda.get_device_name(0)}')
"
```

---

## Next Steps

After successful setup:

1. **Test with Sample Images**: Try different food types
2. **Customize Categories**: Add your favorite foods
3. **Adjust UI**: Modify colors and layout
4. **Deploy**: Share with others
5. **Contribute**: Improve the project

---

**Happy Analyzing! 🍔🔍**
