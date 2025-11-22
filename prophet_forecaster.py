"""
Simple Prophet-based sales forecasting.
"""
import pandas as pd
import numpy as np
import warnings
import os
warnings.filterwarnings('ignore')

# Set environment variable to avoid Stan backend issues
os.environ['PROPHET_LOGGING_LEVEL'] = 'ERROR'

# Import Prophet
try:
    from prophet import Prophet
except ImportError:
    raise ImportError("Prophet not installed. Run: pip install prophet")


def forecast_sales(df, periods=12, store_id=None):
    """
    Simple function to forecast sales using Prophet.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input data with 'date' and 'sales' columns
    periods : int
        Number of months to forecast (default: 12)
    store_id : int, optional
        Filter by store ID
    
    Returns:
    --------
    tuple: (forecast_df, model)
        forecast_df has columns: ds, yhat, yhat_lower, yhat_upper
    """
    from data_processor import prepare_prophet_data
    
    # Prepare data
    prophet_df = prepare_prophet_data(df, store_id=store_id, period='M')
    
    # Ensure we have enough data
    if len(prophet_df) < 2:
        raise ValueError("Not enough data for forecasting. Need at least 2 data points.")
    
    # Initialize Prophet model
    # Using simple parameters to avoid backend issues
    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False,
        interval_width=0.95
    )
    
    # Fit the model
    model.fit(prophet_df)
    
    # Create future dates
    future = model.make_future_dataframe(periods=periods, freq='M')
    
    # Generate forecast
    forecast = model.predict(future)
    
    return forecast, model

