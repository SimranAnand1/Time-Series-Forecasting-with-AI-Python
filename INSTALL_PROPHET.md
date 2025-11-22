# Fixing Prophet Installation Issues

If you're getting the error: `'Prophet' object has no attribute 'stan_backend'`

This is a common Prophet installation issue. Here are solutions:

## Solution 1: Use Conda (Recommended - Most Reliable)

```bash
conda install -c conda-forge prophet
```

## Solution 2: Reinstall Prophet with pip

```bash
pip uninstall prophet
pip install prophet --upgrade
```

## Solution 3: Install with cmdstan

```bash
pip install prophet[cmdstan]
```

## Solution 4: Complete Clean Install

```bash
# Uninstall everything
pip uninstall prophet pystan cmdstanpy

# Reinstall
pip install prophet
```

## After Installation

1. **Restart your terminal/command prompt**
2. **Restart Streamlit app:**
   ```bash
   streamlit run app.py
   ```

## Verify Installation

Test if Prophet works:

```python
from prophet import Prophet
import pandas as pd

# Simple test
df = pd.DataFrame({
    'ds': pd.date_range('2020-01-01', periods=10, freq='M'),
    'y': [100, 120, 110, 130, 125, 140, 135, 150, 145, 160]
})

model = Prophet()
model.fit(df)
print("Prophet installed correctly!")
```

## Still Having Issues?

- Check Python version (Prophet works best with Python 3.8-3.11)
- Try a fresh virtual environment
- Check if you have all dependencies: `pip install -r requirements.txt`

