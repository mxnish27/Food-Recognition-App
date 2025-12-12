import torch
from PIL import Image
from transformers import CLIPProcessor, CLIPModel
import numpy as np

class FoodVisionModel:
    def __init__(self, model_name="openai/clip-vit-large-patch14"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Loading CLIP model on {self.device}...")
        self.model = CLIPModel.from_pretrained(model_name).to(self.device)
        self.processor = CLIPProcessor.from_pretrained(model_name)
        
        self.food_categories = [
            "pizza", "burger", "sushi", "pasta", "salad", "steak", "chicken",
            "fish", "rice", "noodles", "soup", "sandwich", "taco", "burrito",
            "curry", "fried rice", "dumplings", "ramen", "pho", "pad thai",
            "biryani", "kebab", "falafel", "hummus", "bread", "cake", "pie",
            "ice cream", "donut", "cookie", "fruit salad", "smoothie bowl",
            "pancakes", "waffles", "eggs", "bacon", "sausage", "toast",
            "croissant", "bagel", "muffin", "yogurt", "oatmeal", "cereal",
            "french fries", "onion rings", "nachos", "wings", "hot dog"
        ]
        
    def recognize_food(self, image):
        if isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        elif not isinstance(image, Image.Image):
            image = Image.open(image)
        
        image = image.convert("RGB")
        
        text_inputs = [f"a photo of {food}" for food in self.food_categories]
        
        inputs = self.processor(
            text=text_inputs,
            images=image,
            return_tensors="pt",
            padding=True
        ).to(self.device)
        
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits_per_image = outputs.logits_per_image
            probs = logits_per_image.softmax(dim=1)
        
        top_5_indices = probs[0].topk(5).indices.cpu().numpy()
        top_5_probs = probs[0].topk(5).values.cpu().numpy()
        
        results = []
        for idx, prob in zip(top_5_indices, top_5_probs):
            results.append({
                "food": self.food_categories[idx],
                "confidence": float(prob)
            })
        
        return results
    
    def get_image_embedding(self, image):
        if isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        elif not isinstance(image, Image.Image):
            image = Image.open(image)
        
        image = image.convert("RGB")
        
        inputs = self.processor(images=image, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            image_features = self.model.get_image_features(**inputs)
        
        return image_features.cpu().numpy()
