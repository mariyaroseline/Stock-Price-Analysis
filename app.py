import streamlit as st
import pandas as pd
import joblib

from src.data_loader import load_data
from src.preprocessing import clean_data
from src.feature_engineering import create_features

MODEL_PATH = "outputs/model.pkl"

# Page config
st.set_page_config(page_title="Stock Price Analysis", layout="wide")

# STYLE 
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
.card {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR 
st.sidebar.title("Controls")

symbol = st.sidebar.text_input("Stock Symbol", "RELIANCE.NS")
period = st.sidebar.selectbox("Period", ["6mo", "1y", "2y", "5y"])

# LOAD MODEL 
model = joblib.load(MODEL_PATH)

# LOAD DATA 
df = load_data(symbol=symbol, period=period)
df = clean_data(df)
df = create_features(df)
df = df.dropna()

#  HEADER 
st.title("Stock Price Dashboard")

# METRICS 
col1, col2, col3 = st.columns(3)

latest_price = df["Close"].iloc[-1]
prev_price = df["Close"].iloc[-2]
change = latest_price - prev_price

features = ["lag_1", "lag_2", "ma_7", "ma_30"]
latest = df.iloc[-1]

input_data = pd.DataFrame([latest[features]])
prediction = model.predict(input_data)[0]

with col1:
    st.markdown(f"<div class='card'>Latest Price<br><h2>{latest_price:.2f}</h2></div>", unsafe_allow_html=True)

with col2:
    st.markdown(f"<div class='card'>Predicted Price<br><h2>{prediction:.2f}</h2></div>", unsafe_allow_html=True)

with col3:
    st.markdown(f"<div class='card'>Change<br><h2>{change:.2f}</h2></div>", unsafe_allow_html=True)

# TREND INSIGHT
st.subheader("Trend Insight")

if prediction > latest_price:
    st.success("📈 Uptrend expected based on model prediction")
else:
    st.error("📉 Downtrend expected based on model prediction")

#  CHART 
st.subheader("Price Trend")

chart_df = df.set_index("Date")[["Close", "ma_7", "ma_30"]]
st.line_chart(chart_df)

# DATA 
st.subheader("Recent Data")
st.dataframe(df.tail(10), use_container_width=True)

# INSIGHTS 
st.subheader("Key Insights")

st.markdown("""
- The stock shows fluctuating trends with periods of rise and fall.
- MA7 reacts faster to price changes compared to MA30.
- Moving average crossovers indicate possible trend reversals.
- The model uses past values (lag features) to predict future prices.
- Predictions reflect short-term trends but may not capture full market complexity.
""")