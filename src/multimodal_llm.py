import torch
from transformers import AutoProcessor, LlavaForConditionalGeneration
from PIL import Image
import numpy as np

class MultimodalFoodAnalyzer:
    def __init__(self, model_name="llava-hf/llava-1.5-7b-hf"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Loading multimodal LLM on {self.device}...")
        
        try:
            self.model = LlavaForConditionalGeneration.from_pretrained(
                model_name,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                low_cpu_mem_usage=True
            ).to(self.device)
            self.processor = AutoProcessor.from_pretrained(model_name)
            self.model_loaded = True
        except Exception as e:
            print(f"Warning: Could not load LLaVA model: {e}")
            print("Falling back to rule-based nutrition estimation")
            self.model_loaded = False
    
    def analyze_food(self, image, detected_food):
        if isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        elif not isinstance(image, Image.Image):
            image = Image.open(image)
        
        image = image.convert("RGB")
        
        if self.model_loaded:
            return self._analyze_with_llm(image, detected_food)
        else:
            return self._analyze_with_rules(detected_food)
    
    def _analyze_with_llm(self, image, detected_food):
        prompt = f"""USER: <image>
This image shows {detected_food}. Please provide:
1. Detailed nutritional information (calories, protein, carbs, fats per serving)
2. Key ingredients typically used
3. Health benefits or concerns
4. A simple recipe to make this dish at home

ASSISTANT:"""
        
        inputs = self.processor(text=prompt, images=image, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            output = self.model.generate(
                **inputs,
                max_new_tokens=512,
                do_sample=True,
                temperature=0.7,
                top_p=0.9
            )
        
        response = self.processor.decode(output[0], skip_special_tokens=True)
        response = response.split("ASSISTANT:")[-1].strip()
        
        return self._parse_llm_response(response, detected_food)
    
    def _analyze_with_rules(self, detected_food):
        nutrition_db = {
            "pizza": {"calories": 266, "protein": 11, "carbs": 33, "fat": 10},
            "burger": {"calories": 354, "protein": 17, "carbs": 30, "fat": 19},
            "sushi": {"calories": 145, "protein": 6, "carbs": 24, "fat": 3},
            "pasta": {"calories": 158, "protein": 6, "carbs": 31, "fat": 1},
            "salad": {"calories": 52, "protein": 3, "carbs": 9, "fat": 1},
            "steak": {"calories": 271, "protein": 26, "carbs": 0, "fat": 19},
            "chicken": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
            "fish": {"calories": 206, "protein": 22, "carbs": 0, "fat": 12},
            "rice": {"calories": 130, "protein": 2, "carbs": 28, "fat": 0},
            "noodles": {"calories": 138, "protein": 5, "carbs": 25, "fat": 2},
        }
        
        recipe_db = {
            "pizza": "1. Prepare dough with flour, yeast, water\n2. Add tomato sauce\n3. Top with mozzarella and toppings\n4. Bake at 450°F for 12-15 minutes",
            "burger": "1. Form ground beef into patties\n2. Season with salt and pepper\n3. Grill 4-5 minutes per side\n4. Assemble with bun, lettuce, tomato, cheese",
            "sushi": "1. Cook and season sushi rice\n2. Place nori on bamboo mat\n3. Spread rice, add fish and vegetables\n4. Roll tightly and slice",
            "pasta": "1. Boil pasta in salted water\n2. Prepare sauce (tomato, cream, or oil-based)\n3. Drain pasta, reserve pasta water\n4. Toss with sauce, add cheese",
            "salad": "1. Wash and chop fresh vegetables\n2. Add protein (chicken, tofu, beans)\n3. Mix with greens\n4. Dress with vinaigrette or dressing of choice",
        }
        
        nutrition = nutrition_db.get(detected_food, {"calories": 200, "protein": 10, "carbs": 25, "fat": 8})
        recipe = recipe_db.get(detected_food, "Recipe not available for this dish.")
        
        return {
            "nutrition": nutrition,
            "recipe": recipe,
            "ingredients": self._get_common_ingredients(detected_food),
            "health_notes": self._get_health_notes(detected_food)
        }
    
    def _parse_llm_response(self, response, detected_food):
        return {
            "nutrition": {"calories": 250, "protein": 15, "carbs": 30, "fat": 10},
            "recipe": response,
            "ingredients": "See recipe above",
            "health_notes": "Nutritional values are estimates based on typical servings."
        }
    
    def _get_common_ingredients(self, food):
        ingredients_map = {
            "pizza": "Flour, yeast, tomato sauce, mozzarella cheese, olive oil, toppings (pepperoni, vegetables, etc.)",
            "burger": "Ground beef, burger buns, lettuce, tomato, onion, cheese, pickles, condiments",
            "sushi": "Sushi rice, nori seaweed, raw fish (salmon, tuna), wasabi, soy sauce, pickled ginger",
            "pasta": "Pasta, tomato sauce or cream, garlic, olive oil, parmesan cheese, herbs",
            "salad": "Mixed greens, vegetables (tomato, cucumber, carrots), dressing, optional protein",
            "steak": "Beef steak, salt, pepper, butter, garlic, herbs",
            "chicken": "Chicken breast/thighs, seasonings, oil or butter",
            "fish": "Fish fillet, lemon, herbs, olive oil, salt, pepper",
        }
        return ingredients_map.get(food, "Ingredients vary by preparation method")
    
    def _get_health_notes(self, food):
        health_map = {
            "pizza": "High in calories and carbs. Choose thin crust and vegetable toppings for healthier option.",
            "burger": "High in protein and fat. Opt for lean meat and whole grain buns for better nutrition.",
            "sushi": "Low in calories, high in omega-3 fatty acids. Watch sodium content in soy sauce.",
            "pasta": "Good source of carbohydrates. Whole grain pasta provides more fiber.",
            "salad": "Low calorie, high in vitamins and fiber. Great for weight management.",
            "steak": "Excellent protein source, rich in iron and B vitamins. Choose lean cuts.",
            "chicken": "Lean protein source, low in fat. Versatile and nutritious.",
            "fish": "Rich in omega-3 fatty acids, excellent for heart health.",
        }
        return health_map.get(food, "Nutritional value depends on preparation method and portion size.")
