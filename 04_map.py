import pandas as pd
import folium
import requests
import os

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/covid_cleaned.csv")
latest = df.groupby('state')['confirmed'].max().reset_index()
latest.columns = ['state', 'total_confirmed']

print("Downloading GeoJSON...")
geo_url = "https://raw.githubusercontent.com/geohacker/india/master/state/india_telengana.geojson"
try:
    india_geo = requests.get(geo_url, timeout=10).json()
    print("✅ GeoJSON loaded!")
except:
    print("❌ Could not download GeoJSON. Check internet connection.")
    exit()

m = folium.Map(location=[22.5, 80], zoom_start=5, tiles='CartoDB positron')
folium.Choropleth(
    geo_data=india_geo, name="COVID-19",
    data=latest, columns=['state', 'total_confirmed'],
    key_on='feature.properties.NAME_1',
    fill_color='YlOrRd', fill_opacity=0.75,
    legend_name='Total Confirmed Cases'
).add_to(m)
m.save("outputs/india_covid_map.html")
print("✅ Map saved to outputs/india_covid_map.html")
print("Run 05_animated_chart.py next.")