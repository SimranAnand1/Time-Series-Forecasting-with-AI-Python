"""
Simple AI explanation generator using Groq API.
"""
import os
from dotenv import load_dotenv

load_dotenv()


class AIExplainer:
    """Generate AI explanations for sales trends using Groq."""
    
    def __init__(self, api_key=None):
        """
        Initialize AI explainer with Groq.
        
        Parameters:
        -----------
        api_key : str, optional
            Groq API key. If not provided, reads from GROQ_API_KEY environment variable.
        """
        self.api_key = api_key or os.getenv('GROQ_API_KEY')
        if not self.api_key:
            raise ValueError("Groq API key not found. Set GROQ_API_KEY in .env file or pass as parameter. You can disable AI explanations in the app sidebar if you don't have an API key.")
        
        try:
            from groq import Groq
            # Initialize Groq client - simple and direct
            self.client = Groq(api_key=self.api_key)
        except ImportError:
            raise ImportError("groq package not installed. Run: pip install groq --upgrade")
        except (TypeError, ValueError, AttributeError) as e:
            error_str = str(e).lower()
            # Check for specific version compatibility issues
            if 'proxies' in error_str or 'unexpected keyword' in error_str:
                raise ImportError(
                    "Groq package version issue. Please update: pip install groq --upgrade"
                )
            else:
                # Re-raise other initialization errors
                raise ValueError(f"Error initializing Groq client: {str(e)}")
    
    def explain_trends(self, trend_info):
        """Generate explanation of sales trends."""
        prompt = f"""
        Analyze the following sales trend information and provide a clear, business-friendly explanation:
        
        Trend Direction: {trend_info.get('trend_direction', 'unknown')}
        Growth Rate: {trend_info.get('growth_rate', 0):.2f}%
        Mean Sales: ${trend_info.get('mean_sales', 0):.2f}
        Has Seasonality: {trend_info.get('has_seasonality', False)}
        
        Provide a 2-3 sentence explanation in plain English that a business manager would understand.
        Focus on what the trends mean for the business and any actionable insights.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are a business analyst expert at explaining sales trends in simple, actionable terms."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.1
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating explanation: {str(e)}. Please check your Groq API key."
    
    def explain_forecast(self, forecast_summary):
        """Generate explanation of forecast results."""
        prompt = f"""
        Explain the following sales forecast results in plain English:
        
        Forecast Period: {forecast_summary.get('periods', 'N/A')} months
        Expected Sales Range: ${forecast_summary.get('min_forecast', 0):.2f} - ${forecast_summary.get('max_forecast', 0):.2f}
        Average Forecast: ${forecast_summary.get('mean_forecast', 0):.2f}
        Trend: {forecast_summary.get('trend_direction', 'unknown')}
        
        Provide a clear explanation that:
        1. Summarizes what the forecast predicts
        2. Highlights key trends or patterns
        3. Mentions any important considerations
        4. Is written for a business audience (not technical)
        
        Keep it to 3-4 sentences.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are a business analyst expert at explaining sales forecasts in simple, actionable terms."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=250,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating explanation: {str(e)}. Please check your Groq API key."
    
    def analyze_what_if(self, scenario_description, current_data_summary, forecast_baseline):
        """Analyze a what-if scenario."""
        prompt = f"""
        Analyze the following business scenario and provide insights:
        
        Scenario: {scenario_description}
        
        Current Sales Summary:
        - Average Sales: ${current_data_summary.get('mean_sales', 0):.2f}
        - Trend: {current_data_summary.get('trend_direction', 'unknown')}
        - Growth Rate: {current_data_summary.get('growth_rate', 0):.2f}%
        
        Baseline Forecast:
        - Expected Average: ${forecast_baseline.get('mean_forecast', 0):.2f}
        - Trend: {forecast_baseline.get('trend_direction', 'unknown')}
        
        Provide a thoughtful analysis that:
        1. Explains potential impacts of the scenario
        2. Discusses realistic expectations
        3. Mentions factors to consider
        4. Provides actionable recommendations
        
        Write in plain English for business managers. Keep it to 4-5 sentences.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are a business strategist expert at analyzing what-if scenarios and providing actionable insights."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating analysis: {str(e)}. Please check your Groq API key."


def get_explanation_without_api(trend_info):
    """Generate a simple explanation without API (fallback)."""
    direction = trend_info.get('trend_direction', 'stable')
    growth = trend_info.get('growth_rate', 0)
    mean_sales = trend_info.get('mean_sales', 0)
    has_seasonality = trend_info.get('has_seasonality', False)
    
    explanation = f"Sales are showing a {direction} trend with a {growth:.1f}% overall growth rate. "
    explanation += f"Average sales are ${mean_sales:,.2f}. "
    
    if has_seasonality:
        explanation += "The data shows clear seasonal patterns, which is typical for retail sales. "
    else:
        explanation += "Seasonal patterns are not strongly evident in this dataset. "
    
    if growth > 5:
        explanation += "The positive growth trend suggests strong business performance."
    elif growth < -5:
        explanation += "The declining trend may require attention to marketing or operations."
    else:
        explanation += "Sales are relatively stable with moderate fluctuations."
    
    return explanation

