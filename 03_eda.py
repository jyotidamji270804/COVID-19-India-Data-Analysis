import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/covid_cleaned.csv")
df['date'] = pd.to_datetime(df['date'])
sns.set_theme(style="whitegrid")

print("Generating charts...")

top10 = df.groupby('state')['confirmed'].max().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(12, 6))
sns.barplot(x=top10.values, y=top10.index, palette="Blues_r", ax=ax)
ax.set_title("Top 10 States by Total Confirmed Cases", fontsize=16, fontweight='bold')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x/1e6)}M' if x>=1e6 else f'{int(x/1e3)}K'))
plt.tight_layout()
plt.savefig("outputs/top10_states.png", dpi=150)
plt.close()
print("✅ Saved: outputs/top10_states.png")

india = df.groupby('date')['daily_cases'].sum().reset_index()
india['rolling'] = india['daily_cases'].rolling(7).mean()
fig, ax = plt.subplots(figsize=(14, 5))
ax.fill_between(india['date'], india['daily_cases'], alpha=0.2, color='steelblue')
ax.plot(india['date'], india['rolling'], color='#0C2340', linewidth=2, label='7-day avg')
ax.set_title("India — Daily COVID-19 Cases (All Waves)", fontsize=16, fontweight='bold')
ax.legend()
plt.tight_layout()
plt.savefig("outputs/india_waves.png", dpi=150)
plt.close()
print("✅ Saved: outputs/india_waves.png")

top15 = df.groupby('state')['confirmed'].max().sort_values(ascending=False).head(15).index
pivot = df[df['state'].isin(top15)].groupby(['state','month'])['daily_cases'].sum().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(22, 8))
sns.heatmap(pivot, cmap="YlOrRd", linewidths=0.3, ax=ax)
ax.set_title("Monthly Cases Heatmap", fontsize=16, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("outputs/heatmap.png", dpi=150)
plt.close()
print("✅ Saved: outputs/heatmap.png")
print("\n✅ All charts done! Run 04_map.py next.")