import streamlit as st
from PIL import Image
import numpy as np
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "src"))

from src.vision_model import FoodVisionModel
from src.multimodal_llm import MultimodalFoodAnalyzer

st.set_page_config(
    page_title="🍔 AI Food Recognition & Nutrition Analyzer",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4, #45B7D1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .food-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .nutrition-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .recipe-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem;
        font-size: 1.1rem;
        font-weight: bold;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    vision_model = FoodVisionModel()
    llm_analyzer = MultimodalFoodAnalyzer()
    return vision_model, llm_analyzer

st.markdown('<div class="main-header">🍔 AI Food Recognition & Nutrition Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Upload a food image to get instant nutrition info and recipe ideas powered by multimodal AI</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("ℹ️ About")
    st.write("""
    This app uses cutting-edge multimodal AI:
    
    **🔍 Vision Model:** CLIP (Contrastive Language-Image Pre-training)
    - Recognizes 50+ food categories
    - High accuracy food classification
    
    **🧠 Multimodal LLM:** LLaVA (Large Language and Vision Assistant)
    - Analyzes food images
    - Generates nutrition info
    - Provides recipe suggestions
    
    **✨ Features:**
    - Real-time food recognition
    - Detailed nutritional breakdown
    - Recipe recommendations
    - Health insights
    """)
    
    st.header("🎯 How to Use")
    st.write("""
    1. Upload a food image
    2. Click 'Analyze Food'
    3. Get instant results!
    """)
    
    st.header("📊 Model Info")
    with st.spinner("Loading models..."):
        try:
            vision_model, llm_analyzer = load_models()
            st.success("✅ Models loaded successfully!")
            st.info(f"🖥️ Running on: {'GPU' if llm_analyzer.device == 'cuda' else 'CPU'}")
        except Exception as e:
            st.error(f"⚠️ Error loading models: {str(e)}")

col1, col2 = st.columns([1, 1])

with col1:
    st.header("📸 Upload Food Image")
    uploaded_file = st.file_uploader(
        "Choose an image...",
        type=["jpg", "jpeg", "png"],
        help="Upload a clear image of food for best results"
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)
        
        analyze_button = st.button("🔍 Analyze Food", type="primary")
    else:
        st.info("👆 Upload an image to get started!")
        analyze_button = False

with col2:
    st.header("📊 Analysis Results")
    
    if uploaded_file is not None and analyze_button:
        with st.spinner("🔍 Recognizing food..."):
            try:
                vision_model, llm_analyzer = load_models()
                
                results = vision_model.recognize_food(image)
                
                st.subheader("🎯 Detected Food Items")
                for i, result in enumerate(results[:3]):
                    confidence_pct = result['confidence'] * 100
                    st.markdown(f"""
                    <div class="food-card">
                        <h3>#{i+1} {result['food'].title()}</h3>
                        <p>Confidence: {confidence_pct:.1f}%</p>
                        <div style="background: rgba(255,255,255,0.3); border-radius: 5px; height: 10px;">
                            <div style="background: white; width: {confidence_pct}%; height: 100%; border-radius: 5px;"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                top_food = results[0]['food']
                
                with st.spinner(f"🧠 Analyzing {top_food}..."):
                    analysis = llm_analyzer.analyze_food(image, top_food)
                    
                    st.subheader("🥗 Nutritional Information")
                    nutrition = analysis['nutrition']
                    
                    col_a, col_b, col_c, col_d = st.columns(4)
                    with col_a:
                        st.metric("🔥 Calories", f"{nutrition['calories']} kcal")
                    with col_b:
                        st.metric("🥩 Protein", f"{nutrition['protein']}g")
                    with col_c:
                        st.metric("🍞 Carbs", f"{nutrition['carbs']}g")
                    with col_d:
                        st.metric("🧈 Fat", f"{nutrition['fat']}g")
                    
                    st.markdown(f"""
                    <div class="nutrition-card">
                        <h3>📋 Ingredients</h3>
                        <p>{analysis['ingredients']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f"""
                    <div class="nutrition-card">
                        <h3>💚 Health Notes</h3>
                        <p>{analysis['health_notes']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.subheader("👨‍🍳 Recipe Suggestion")
                    st.markdown(f"""
                    <div class="recipe-card">
                        <h3>How to Make {top_food.title()}</h3>
                        <p style="white-space: pre-line;">{analysis['recipe']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                st.success("✅ Analysis complete!")
                
            except Exception as e:
                st.error(f"❌ Error during analysis: {str(e)}")
                st.info("💡 Try uploading a different image or check your internet connection.")
    elif not uploaded_file:
        st.info("👈 Upload an image to see results here")
    else:
        st.info("👆 Click 'Analyze Food' to start")

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>Built with ❤️ using CLIP, LLaVA, and Streamlit</p>
    <p>⚠️ Nutritional information is estimated and may vary based on preparation methods and portion sizes.</p>
</div>
""", unsafe_allow_html=True)
