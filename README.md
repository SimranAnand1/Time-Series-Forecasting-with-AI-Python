# AI-Powered Sales Forecaster

A simple, beginner-friendly sales forecasting application using Prophet and AI-generated explanations.

## Features

- **Simple Forecasting**: Uses Prophet for easy-to-understand sales predictions
- **AI Explanations**: Generates plain English explanations using Groq API
- **What-If Scenarios**: Analyze potential business scenarios
- **Interactive Dashboard**: User-friendly Streamlit interface
- **Beginner-Friendly**: Clean, simple code perfect for learning

## Project Structure

```
AI_Sales_Forecaster/
├── store_sales.csv              # Dataset
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── .env                         # Environment variables (create this)
├── data_processor.py            # Simple data preprocessing
├── prophet_forecaster.py        # Prophet forecasting (simplified)
├── ai_explainer.py              # AI explanation generator (Groq)
├── app.py                       # Streamlit application
└── notebooks/
    └── sales_forecasting_demo.ipynb  # Simple demo notebook
```

## Quick Start (5 minutes)

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Groq API key** (optional, for AI explanations)
   - Get free API key from https://console.groq.com
   - Create a `.env` file in the project root
   - Add: `GROQ_API_KEY=your_api_key_here`

3. **Run the app**
   ```bash
   streamlit run app.py
   ```

That's it! The app will open in your browser.

## Usage

### Streamlit App
1. Select a store from the dropdown
2. Click "Generate Forecast" to see predictions
3. Enable AI explanations to get insights in plain English
4. Try "What-If" scenarios to analyze business questions

### Jupyter Notebook
Open `notebooks/sales_forecasting_demo.ipynb` to see step-by-step code examples.

## Dataset

The `store_sales.csv` file contains:
- `date`: Date of the sale
- `store`: Store ID
- `sales`: Sales amount
- `promo`: Promotion flag (0/1)
- `holiday`: Holiday flag (0/1)

## Technologies Used

- **Python**: Core language
- **Prophet**: Facebook's time-series forecasting (simple & powerful)
- **Streamlit**: Web app framework
- **Groq API**: Fast AI explanations (free tier available)
- **Plotly**: Interactive visualizations

## Perfect For

- Beginners learning time-series forecasting
- Business users who want actionable insights
- Webinars and workshops (1.5 hour sessions)
- Quick demos and prototypes

## License

MIT License

