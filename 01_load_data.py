import pandas as pd

print("=" * 50)
print("         COVID-19 INDIA — LOAD DATA")
print("=" * 50)

df = pd.read_csv("data/covid_19_india.csv")

print(f"\n Rows    : {df.shape[0]}")
print(f" Columns : {df.shape[1]}")

print("\n--- Column Names ---")
for col in df.columns:
    print(f"  • {col}")

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Unique States ---")
states = df['State/UnionTerritory'].unique()
print(f"  Total States: {len(states)}")
for s in sorted(states):
    print(f"  • {s}")

print("\n✅ Data loaded! Run 02_clean_data.py next.")