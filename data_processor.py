"""
Simple data preprocessing functions for sales forecasting.
"""
import pandas as pd
import numpy as np


def load_data(file_path='store_sales.csv'):
    """Load and preprocess the sales dataset."""
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    return df


def prepare_prophet_data(df, store_id=None, period='M'):
    """
    Prepare data in Prophet format (needs 'ds' for date and 'y' for sales).
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe with 'date' and 'sales' columns
    store_id : int, optional
        Filter by specific store ID
    period : str
        Aggregation period ('M'=monthly, 'W'=weekly)
    
    Returns:
    --------
    pd.DataFrame with 'ds' (date) and 'y' (sales) columns
    """
    df_copy = df.copy()
    
    # Filter by store if specified
    if store_id:
        df_copy = df_copy[df_copy['store'] == store_id]
    
    # Aggregate sales by period
    aggregated = df_copy.groupby(pd.Grouper(key='date', freq=period)).agg({
        'sales': 'sum'
    }).reset_index()
    
    # Rename columns for Prophet
    aggregated = aggregated.rename(columns={'date': 'ds', 'sales': 'y'})
    aggregated = aggregated[aggregated['y'].notna()]
    
    return aggregated


def detect_trends(df):
    """
    Detect basic trends in the sales data.
    
    Returns:
    --------
    dict with trend information
    """
    df_sorted = df.sort_values('ds')
    
    # Calculate growth rate
    if len(df_sorted) >= 2:
        growth_rate = ((df_sorted['y'].iloc[-1] - df_sorted['y'].iloc[0]) / 
                      df_sorted['y'].iloc[0]) * 100
    else:
        growth_rate = 0
    
    # Simple trend direction
    if len(df_sorted) >= 3:
        recent_avg = df_sorted['y'].iloc[-3:].mean()
        earlier_avg = df_sorted['y'].iloc[:3].mean()
        trend_direction = 'increasing' if recent_avg > earlier_avg else 'decreasing'
    else:
        trend_direction = 'stable'
    
    # Check for seasonality (if we have at least 12 months)
    has_seasonality = False
    if len(df_sorted) >= 12:
        monthly_avg = df_sorted.groupby(df_sorted['ds'].dt.month)['y'].mean()
        if monthly_avg.std() / monthly_avg.mean() > 0.1:
            has_seasonality = True
    
    return {
        'trend_direction': trend_direction,
        'growth_rate': growth_rate,
        'has_seasonality': has_seasonality,
        'mean_sales': df_sorted['y'].mean(),
        'max_sales': df_sorted['y'].max(),
        'min_sales': df_sorted['y'].min()
    }

