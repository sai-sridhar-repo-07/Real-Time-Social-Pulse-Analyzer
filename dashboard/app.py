import streamlit as st
import requests
import pandas as pd
import time

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Real-Time Social Pulse Analyzer",
    layout="wide"
)

st.title("📊 Real-Time Social Pulse Analyzer")

# ----------------------------
# Helper functions
# ----------------------------
def fetch(endpoint):
    try:
        res = requests.get(f"{BACKEND_URL}{endpoint}", timeout=2)
        return res.json()
    except Exception:
        return None


def sentiment_df(data):
    if not data or data.get("total", 0) == 0:
        return pd.DataFrame(columns=["sentiment", "value"])

    return pd.DataFrame({
        "sentiment": ["positive", "neutral", "negative"],
        "value": [
            data.get("positive", 0),
            data.get("neutral", 0),
            data.get("negative", 0)
        ]
    })


# ----------------------------
# Layout
# ----------------------------
col1, col2 = st.columns(2)

# ============================
# GLOBAL SENTIMENT
# ============================
with col1:
    st.subheader("🌍 Global Sentiment")

    global_data = fetch("/sentiment/global")
    df = sentiment_df(global_data)

    if not df.empty:
        st.bar_chart(df.set_index("sentiment"))
    else:
        st.info("No global sentiment data yet")

# ============================
# GEO SENTIMENT
# ============================
with col2:
    st.subheader("📍 Geo Sentiment")

    geo_data = fetch("/sentiment/geo")

    if geo_data:
        geo_df = pd.DataFrame.from_dict(geo_data, orient="index")
        st.dataframe(geo_df)
    else:
        st.info("No geo sentiment data yet")

# ============================
# ASPECT SENTIMENT
# ============================
st.subheader("🔎 Aspect-Based Sentiment")

aspect_data = fetch("/sentiment/aspect")

if aspect_data:
    aspect_df = pd.DataFrame.from_dict(aspect_data, orient="index")
    st.dataframe(aspect_df)
else:
    st.info("No aspect sentiment data yet")

# ----------------------------
# Auto refresh
# ----------------------------
st.caption("⏱ Auto-refresh every 5 seconds")
time.sleep(5)
st.rerun()

