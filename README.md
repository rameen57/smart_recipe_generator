# Smart Recipe Generator

Streamlit app that generates a recipe from the ingredients you have and a chosen cuisine, using the Groq API.

## Features

- Enter comma-separated ingredients and choose a cuisine (Italian, Indian, Chinese, Mexican, or American).
- Sends a prompt to Groq and displays the generated recipe.
- Saves generated recipes in `recipes.txt` and their names in `recipes_name.txt`.

## Repository contents

```
app.py              # Streamlit application
requirements.txt    # streamlit, python-dotenv, requests
recipes.txt         # saved recipes
recipes_name.txt    # saved recipe names
.gitignore          # ignores .env, virtual environments and Python caches
```

## Requirements

- Python 3.10 or newer
- Visual Studio Code (Python extension recommended)
- A Groq API key from the Groq console

## How to run in VS Code

1. Clone and open the project:

   ```bash
   git clone https://github.com/rameen57/smart_recipe_generator.git
   cd smart_recipe_generator
   code .
   ```

2. Create a file named `.env` in the project folder (next to `app.py`):

   ```dotenv
   GROQ_API_KEY=your_key_here
   GROQ_API_URL=https://api.groq.com/openai/v1/chat/completions
   ```

3. Open the integrated terminal (**Terminal > New Terminal**) and run:

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux:
   # source .venv/bin/activate
   python -m pip install -r requirements.txt
   streamlit run app.py
   ```

   If PowerShell blocks the activation script, run `.venv\Scripts\activate` in Command Prompt instead, or run the commands with `.venv\Scripts\python.exe` directly.

4. Open the URL Streamlit prints (default: <http://localhost:8501>).

## Notes

- Never commit `.env`. It is listed in `.gitignore`; use a placeholder or `.env.example` if you share configuration.
- If you previously committed or shared a Groq API key, revoke it in the Groq console and create a new key.
- The model is hardcoded as `gemma2-9b-it` in `app.py`. If Groq reports that the model is unavailable or decommissioned, change the `"model"` value in `app.py` to a model currently listed in the Groq console.
- The app requires an internet connection and a valid Groq API key.
