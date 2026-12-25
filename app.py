import streamlit as st
import os
import requests
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = os.getenv("GROQ_API_URL")
DEMO_MOCK_LLM = os.getenv("DEMO_MOCK_LLM", "").lower() in ("1", "true", "yes")

RECIPES_FILE = "recipes.txt"
RECIPES_NAME_FILE = "recipes_name.txt"

st.title('Smart Recipe Generator')
st.write("Welcome! Let's generate some delicious recipes.")

def mock_recipe(ingredients, cuisine):
    main = (ingredients.split(",")[0].strip() or "Mixed Veg").title()
    return f"""{main} {cuisine} Delight (DEMO MOCK OUTPUT - not live AI)

Ingredients:
- {ingredients}
- 1 tbsp olive oil
- 2 cloves garlic, minced
- 1/2 tsp salt, 1/2 tsp black pepper
- Fresh herbs for garnish

Steps:
1. Prep and chop the listed ingredients: {ingredients}.
2. Heat oil in a pan over medium heat; saute garlic until fragrant.
3. Add main ingredients and cook 8-10 minutes, stirring occasionally.
4. Season with salt, pepper, and {cuisine.lower()} spices to taste.
5. Simmer 5 minutes, garnish, and serve hot.

Servings: 2 | Time: 25 min
Source: deterministic demo mode (DEMO_MOCK_LLM=true). No API key used."""

def get_recipe(ingredients, cuisine):
    if DEMO_MOCK_LLM or not GROQ_API_KEY:
        return mock_recipe(ingredients, cuisine), None
    messages = [{"role": "user", "content": f"Generate a recipe using the following ingredients: {ingredients} and cuisine: {cuisine}."}]
    payload = {"model": "gemma2-9b-it", "messages": messages}
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    response = requests.post(GROQ_API_URL, json=payload, headers=headers, timeout=30)
    if response.status_code == 200:
        recipe_data = response.json()
        return recipe_data.get('choices')[0].get('message').get('content'), None
    return None, f"Failed to fetch recipes. Status code: {response.status_code}"

if DEMO_MOCK_LLM:
    st.info("Demo mode: DEMO_MOCK_LLM=true. Showing deterministic sample recipe output (no Groq API call).")

ingredients = st.text_input("Add ingredients (comma-separated):")
cuisine_options = ["Italian", "Indian", "Chinese", "Mexican", "American"]
cuisine = st.selectbox("Select Cuisine:", cuisine_options)

if 'generated_recipe' not in st.session_state:
    st.session_state.generated_recipe = None

if st.button("Find Recipes"):
    if ingredients:
        recipe, err = get_recipe(ingredients, cuisine)
        if err:
            st.error(err)
        else:
            st.session_state.generated_recipe = recipe
            st.success("Here's a delicious recipe for you!")
            st.write(st.session_state.generated_recipe)
    else:
        st.warning("Please enter some ingredients to find recipes.")

if st.button("Save Recipe"):
    if st.session_state.generated_recipe:
        recipe_name = st.session_state.generated_recipe.split('\n')[0]
        with open(RECIPES_NAME_FILE, "a", encoding="utf-8") as name_file:
            name_file.write(recipe_name + "\n")
        with open(RECIPES_FILE, "a", encoding="utf-8") as recipe_file:
            recipe_file.write(st.session_state.generated_recipe.strip() + "\n\n")
        st.success(f"Recipe '{recipe_name}' saved successfully!")
    else:
        st.warning("No recipe to save. Please generate a recipe first.")

st.write("Your Saved Recipes")
if os.path.exists(RECIPES_NAME_FILE):
    with open(RECIPES_NAME_FILE, "r", encoding="utf-8") as name_file:
        saved_recipe_names = [name.strip() for name in name_file.readlines()]
    if saved_recipe_names:
        st.selectbox("Select a recipe to delete:", saved_recipe_names)
