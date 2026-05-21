import pandas as pd
import numpy as np

print("=" * 50)
print("       COVID-19 INDIA — CLEAN DATA")
print("=" * 50)

df = pd.read_csv("data/covid_19_india.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace("/", "_")
df['date'] = pd.to_datetime(df['date'])
df.rename(columns={'state_unionterritory': 'state'}, inplace=True)
df.sort_values(['state', 'date'], inplace=True)
df.reset_index(drop=True, inplace=True)
df.fillna(0, inplace=True)

df['daily_cases']     = df.groupby('state')['confirmed'].diff().fillna(0).clip(lower=0)
df['daily_deaths']    = df.groupby('state')['deaths'].diff().fillna(0).clip(lower=0)
df['daily_recovered'] = df.groupby('state')['cured'].diff().fillna(0).clip(lower=0)
df['cfr']             = (df['deaths'] / df['confirmed'].replace(0, np.nan) * 100).fillna(0).round(2)
df['rolling_avg']     = df.groupby('state')['daily_cases'].transform(lambda x: x.rolling(7).mean()).fillna(0).round(0)
df['month']           = df['date'].dt.to_period('M').astype(str)
df['year']            = df['date'].dt.year

df.to_csv("data/covid_cleaned.csv", index=False)
print(f"\n✅ Cleaned! Shape: {df.shape}")
print(" Saved to data/covid_cleaned.csv")
print(" Run 03_eda.py next.")