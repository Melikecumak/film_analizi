import plotly.express as px
import streamlit as st
import requests

st.set_page_config(page_title= "Deprem Takipçisi", layout="wide")
st_title=("Dünya Geneli Deprem Takipçisi")

url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/1.0_day.geojson"
yanit = requests.get(url)
veri = yanit.json()
tüm_depremler = veri["features"]

deprem_boyutu = []
deprem_turu = []
longitude = []
latitude = []

for deprem in tüm_depremler:
    deprem_boyutu.append(deprem["properties"] ["mag"])
    deprem_turu.append(deprem["properties"]["magType"])
    longitude.append(deprem["geometry"]["coordinates"][0])
    latitude.append(deprem["geometry"]["coordinates"][1])

fig = px.scatter_geo(data_frame=tüm_depremler, color=deprem_turu, size=deprem_boyutu, lat=latitude, lon=longitude)
fig.show()
st.plotly_chart(fig, width="stretch")