import pandas as pd
import plotly.express as px

df = pd.read_csv("data/covid_cleaned.csv")
top10 = df.groupby('state')['confirmed'].max().sort_values(ascending=False).head(10).index
df = df[df['state'].isin(top10)]
monthly = df.groupby(['state','month'])['daily_cases'].sum().reset_index()
monthly.columns = ['state','month','monthly_cases']
monthly = monthly.sort_values('month')

fig = px.bar(monthly, x='state', y='monthly_cases',
             animation_frame='month', color='monthly_cases',
             color_continuous_scale='Reds',
             title='Monthly COVID-19 Cases by State — Animated',
             range_y=[0, monthly['monthly_cases'].max()*1.1])
fig.update_layout(xaxis_tickangle=-45)
print("✅ Opening animated chart in browser...")
fig.show()
print("Run app.py next for the full dashboard!")