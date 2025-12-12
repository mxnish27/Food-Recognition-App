# 🍔 AI Food Recognition & Nutrition Analyzer

A cutting-edge **multimodal AI application** that combines computer vision and large language models to recognize food from images and provide detailed nutritional information and recipe suggestions.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-orange)
![Transformers](https://img.shields.io/badge/Transformers-4.35%2B-yellow)

## 🌟 Features

- **🔍 Advanced Food Recognition**: Uses OpenAI's CLIP model to identify 50+ food categories with high accuracy
- **🧠 Multimodal AI Analysis**: Leverages LLaVA (Large Language and Vision Assistant) for intelligent food analysis
- **📊 Nutritional Breakdown**: Get detailed calorie, protein, carbs, and fat information
- **👨‍🍳 Recipe Suggestions**: Receive step-by-step cooking instructions
- **💚 Health Insights**: Learn about ingredients and health considerations
- **🎨 Beautiful UI**: Modern, responsive Streamlit interface with gradient designs

## 🏗️ Architecture

This application uses a **two-stage multimodal pipeline**:

1. **Vision Stage (CLIP)**: 
   - Encodes images and text into a shared embedding space
   - Performs zero-shot classification across food categories
   - Returns top-5 predictions with confidence scores

2. **Analysis Stage (LLaVA)**:
   - Takes the image and detected food type
   - Generates comprehensive nutritional analysis
   - Provides recipe recommendations and health insights
   - Falls back to rule-based system if LLM unavailable

## 📋 Prerequisites

- Python 3.8 or higher
- 8GB+ RAM (16GB recommended for LLaVA model)
- GPU with CUDA support (optional but recommended for faster inference)
- Internet connection for initial model downloads

## 🚀 Quick Start

### 1. Clone or Download the Project

```bash
cd food-recognition-app
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: First-time installation will download ~2GB of model weights. This may take several minutes depending on your internet connection.

### 4. Run the Application

```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

## 📱 How to Use

1. **Upload Image**: Click "Browse files" and select a food image (JPG, JPEG, or PNG)
2. **Analyze**: Click the "🔍 Analyze Food" button
3. **View Results**: 
   - See top 3 food predictions with confidence scores
   - Review nutritional information (calories, protein, carbs, fat)
   - Read ingredient lists and health notes
   - Get recipe suggestions

## 🛠️ Project Structure

```
food-recognition-app/
├── app.py                      # Main Streamlit application
├── src/
│   ├── __init__.py
│   ├── vision_model.py         # CLIP-based food recognition
│   └── multimodal_llm.py       # LLaVA-based analysis
├── requirements.txt            # Python dependencies
├── setup.py                    # Package installation script
├── README.md                   # This file
└── PROJECT_OVERVIEW.md         # Detailed technical documentation
```

## 🔧 Configuration

### Using CPU Only

If you don't have a GPU, the app will automatically use CPU. Note that inference will be slower.

### Using Different Models

You can modify the model names in the source files:

**`src/vision_model.py`:**
```python
model_name="openai/clip-vit-large-patch14"  # Change to other CLIP variants
```

**`src/multimodal_llm.py`:**
```python
model_name="llava-hf/llava-1.5-7b-hf"  # Change to other LLaVA variants
```

### Adding More Food Categories

Edit the `food_categories` list in `src/vision_model.py`:
```python
self.food_categories = [
    "pizza", "burger", "sushi", 
    # Add your categories here
]
```

## 🌐 Deployment

### Deploy to Streamlit Cloud (Free)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Deploy with one click!

**Note**: Streamlit Cloud has memory limitations. For production use with LLaVA, consider other platforms.

### Deploy to Hugging Face Spaces

1. Create account at [huggingface.co](https://huggingface.co)
2. Create new Space with Streamlit SDK
3. Upload your files
4. Space will auto-deploy

### Deploy to AWS/GCP/Azure

For production deployment with GPU support:

**Docker Deployment:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t food-recognition-app .
docker run -p 8501:8501 food-recognition-app
```

### Deploy to Heroku

1. Create `Procfile`:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

## 🔍 Troubleshooting

### Models Not Loading
- **Issue**: Out of memory errors
- **Solution**: Use CPU mode or reduce model size. Comment out LLaVA initialization in `src/multimodal_llm.py` to use rule-based fallback

### Slow Inference
- **Issue**: Analysis takes too long
- **Solution**: Use GPU if available, or switch to smaller CLIP model variant

### Import Errors
- **Issue**: Module not found errors
- **Solution**: Ensure virtual environment is activated and all dependencies installed:
```bash
pip install -r requirements.txt --upgrade
```

### Port Already in Use
- **Issue**: Streamlit can't start on port 8501
- **Solution**: Use different port:
```bash
streamlit run app.py --server.port=8502
```

## 📊 Model Information

### CLIP (Vision Model)
- **Size**: ~1.7GB
- **Architecture**: Vision Transformer (ViT-L/14)
- **Training Data**: 400M image-text pairs
- **Capabilities**: Zero-shot image classification

### LLaVA (Multimodal LLM)
- **Size**: ~13GB (7B parameter model)
- **Architecture**: Vision encoder + LLaMA language model
- **Capabilities**: Visual question answering, image captioning, reasoning

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Add more food categories
- Improve nutrition database
- Add meal planning features
- Support for multiple languages
- Calorie tracking over time

## ⚠️ Disclaimer

This application provides **estimated** nutritional information based on typical serving sizes and preparation methods. Actual values may vary significantly based on:
- Specific ingredients used
- Cooking methods
- Portion sizes
- Brand variations

**Always consult with healthcare professionals for dietary advice.**

## 📚 Resources

- [CLIP Paper](https://arxiv.org/abs/2103.00020)
- [LLaVA Paper](https://arxiv.org/abs/2304.08485)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)

## 🙏 Acknowledgments

- OpenAI for CLIP model
- Haotian Liu et al. for LLaVA
- Hugging Face for model hosting and transformers library
- Streamlit for the amazing web framework

---

**Built with ❤️ using multimodal AI**
