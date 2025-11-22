# Quick Setup Guide for Webinar

## For Presenters (5 minutes setup)

1. **Install Python packages:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get Groq API Key (free):**
   - Visit: https://console.groq.com
   - Sign up (free)
   - Create API key
   - Create `.env` file with: `GROQ_API_KEY=your_key_here`

3. **Test the app:**
   ```bash
   streamlit run app.py
   ```

## For Participants (10 minutes setup)

1. **Download/Clone the project**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional: Set up Groq API for AI explanations**
   - Get free key from https://console.groq.com
   - Create `.env` file with your key
   - Or skip this and use the app without AI explanations

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

## Webinar Flow (1.5 hours)

### Part 1: Introduction (10 min)
- What is time-series forecasting?
- Why Prophet?
- Demo the Streamlit app

### Part 2: Hands-on with Notebook (30 min)
- Open `notebooks/sales_forecasting_demo.ipynb`
- Walk through each step:
  1. Load data
  2. Prepare data
  3. Visualize trends
  4. Generate forecast
  5. Interpret results

### Part 3: Streamlit App Demo (20 min)
- Show all features:
  - Overview tab
  - Forecast tab
  - What-If scenarios
  - AI explanations

### Part 4: Code Walkthrough (20 min)
- Explain key files:
  - `data_processor.py` - Simple data prep
  - `prophet_forecaster.py` - One function to forecast
  - `ai_explainer.py` - Groq integration
  - `app.py` - Streamlit interface

### Part 5: Q&A and Customization (10 min)
- Answer questions
- Show how to customize
- Next steps

## Key Teaching Points

1. **Prophet is simple**: One function call to get forecasts
2. **Data prep matters**: Monthly aggregation works best
3. **Visualization helps**: Plotly makes it easy
4. **AI adds value**: Groq makes explanations accessible
5. **Business focus**: Always explain in plain English

## Common Issues

**Issue**: Prophet installation fails or "stan_backend" error
- **Solution 1 (Recommended)**: Use conda:
  ```bash
  conda install -c conda-forge prophet
  ```
- **Solution 2**: Reinstall Prophet:
  ```bash
  pip uninstall prophet
  pip install prophet --upgrade
  ```
- **Solution 3**: If still having issues, try:
  ```bash
  pip install prophet[cmdstan]
  ```
- **Note**: After reinstalling, restart your Streamlit app

**Issue**: Groq API errors
- **Solution**: Check API key in `.env` file, or disable AI explanations

**Issue**: Streamlit won't start
- **Solution**: Check port 8501 is free, or use: `streamlit run app.py --server.port 8502`

## Files to Focus On

For beginners, focus on:
1. `app.py` - See how it all comes together
2. `prophet_forecaster.py` - Just one function!
3. `notebooks/sales_forecasting_demo.ipynb` - Step-by-step learning

