import os
import requests
import pandas as pd
import streamlit as st

API_URL = os.environ.get("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Server Monitor", layout="wide")
st.title("Server Monitor Dashboard")

hosts = requests.get(f"{API_URL}/hosts", timeout=5).json()

if not hosts:
    st.info("Brak hostów — uruchom agenta, żeby zaczął wysyłać metryki.")
    st.stop()

host_names = [h["name"] for h in hosts]
selected = st.selectbox("Wybierz host", host_names)

limit = st.slider("Liczba próbek", 50, 500, 200, 50)

metrics = requests.get(f"{API_URL}/metrics/{selected}?limit={limit}", timeout=5).json()
df = pd.DataFrame(metrics)
df["ts"] = pd.to_datetime(df["ts"])

st.subheader(f"Metryki: {selected}")
st.line_chart(df.set_index("ts")[["cpu", "ram", "disk", "load1"]])

st.dataframe(df.tail(20), use_container_width=True)
