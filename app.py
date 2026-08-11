from pathlib import Path

import streamlit as st

from src.data_loader import load_futures_data
from src.spread_analysis import analyze_spread
from src.indicators import calculate_indicators
from src.visualization import (
    price_comparison_chart,
    spread_chart,
    zscore_chart,
)

st.set_page_config(
    page_title="Futures Calendar Spread Analyzer",
    page_icon="📊",
    layout="wide",
)

st.title("Futures Calendar Spread Analyzer")
st.caption(
    "A basic quantitative analysis tool for comparing near-month "
    "and far-month futures contracts."
)

DATA_PATH = Path(__file__).parent / "data" / "sample_futures_data.csv"

try:
    df = load_futures_data(DATA_PATH)
except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

window = st.sidebar.slider(
    "Rolling Window",
    min_value=10,
    max_value=60,
    value=20,
)

threshold = st.sidebar.slider(
    "Z-Score Threshold",
    min_value=1.0,
    max_value=3.0,
    value=2.0,
    step=0.5,
)

df = analyze_spread(
    df,
    window=window,
    threshold=threshold,
)

df = calculate_indicators(
    df,
    window=window,
)

latest = df.iloc[-1]

st.subheader("Market Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Near-Month",
    f"{latest['Near_Month']:.2f}",
)

col2.metric(
    "Far-Month",
    f"{latest['Far_Month']:.2f}",
)

col3.metric(
    "Current Spread",
    f"{latest['Calendar_Spread']:.2f}",
)

zscore = latest["Spread_ZScore"]

col4.metric(
    "Spread Z-Score",
    "N/A" if zscore != zscore else f"{zscore:.2f}",
)

st.divider()

st.subheader("Contract Price Comparison")
st.plotly_chart(
    price_comparison_chart(df),
    use_container_width=True,
)

st.subheader("Calendar Spread Analysis")
st.plotly_chart(
    spread_chart(df),
    use_container_width=True,
)

st.subheader("Spread Z-Score")
st.plotly_chart(
    zscore_chart(df, threshold),
    use_container_width=True,
)

st.subheader("Historical Opportunity Analysis")

wide_count = (df["Spread_Signal"] == "Wide").sum()
narrow_count = (df["Spread_Signal"] == "Narrow").sum()

col1, col2, col3 = st.columns(3)

col1.metric("Wide Spread Observations", wide_count)
col2.metric("Narrow Spread Observations", narrow_count)

signal = latest["Spread_Signal"]
col3.metric("Current Signal", signal)

st.info(
    "A 'Wide' or 'Narrow' signal means the current spread is unusually "
    "far from its recent rolling average based on the selected Z-score "
    "threshold. It is a historical analytical signal, not a trading recommendation."
)

st.subheader("Recent Data")

display_columns = [
    "Date",
    "Near_Month",
    "Far_Month",
    "Calendar_Spread",
    "Spread_Mean",
    "Spread_ZScore",
    "Spread_Signal",
]

st.dataframe(
    df[display_columns].tail(20),
    use_container_width=True,
)
