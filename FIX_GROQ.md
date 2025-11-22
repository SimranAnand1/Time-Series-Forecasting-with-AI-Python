# Fixing Groq API Error

If you're getting the error: `Client.init() got an unexpected keyword argument 'proxies'`

This is a Groq package version compatibility issue. Here's how to fix it:

## Quick Fix

```bash
pip install groq --upgrade
```

Then **restart your Streamlit app**.

## Complete Fix

1. **Uninstall and reinstall Groq:**
   ```bash
   pip uninstall groq
   pip install groq --upgrade
   ```

2. **Verify installation:**
   ```bash
   pip show groq
   ```
   You should see version 0.4.1 or higher.

3. **Restart Streamlit:**
   ```bash
   streamlit run app.py
   ```

## Alternative: Use Latest Version

If the issue persists, try installing the latest version:

```bash
pip install groq --upgrade --no-cache-dir
```

## Test Groq Installation

You can test if Groq works:

```python
from groq import Groq
import os

# Make sure you have GROQ_API_KEY set
api_key = os.getenv('GROQ_API_KEY')
if api_key:
    client = Groq(api_key=api_key)
    print("Groq initialized successfully!")
else:
    print("Please set GROQ_API_KEY in your .env file")
```

## If Still Having Issues

1. **Check Python version**: Groq works best with Python 3.8-3.11
2. **Check your .env file**: Make sure `GROQ_API_KEY=your_key_here` is set correctly
3. **Try a fresh virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Note

If you don't want to use AI explanations, you can disable them in the Streamlit app sidebar by unchecking "Enable AI Explanations". The app will work fine without Groq.

