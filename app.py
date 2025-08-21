import streamlit as st
import yfinance as yf
import mplfinance as mpf
import pandas as pd
from io import BytesIO

# App Title
st.title("📈 Stock Market Visualizer")

# User Inputs
ticker = st.text_input("Enter Stock Symbol (e.g. AAPL, TSLA, MSFT):", "AAPL")
period = st.selectbox("Select Period", ["1mo","3mo","6mo","1y","2y","5y","max"])
interval = st.selectbox("Select Interval", ["1d","1wk","1mo"])

# Button to generate chart
if st.button("Generate Chart"):
    # Fetch stock data
    df = yf.download(ticker, period=period, interval=interval)

    if not df.empty:
        # 🔹 Fix for MultiIndex columns (in case Yahoo returns them)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # 🔹 Clean numeric columns
        for col in ["Open", "High", "Low", "Close", "Volume"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        # 🔹 Drop invalid rows
        df = df.dropna()

        # 🔹 Save candlestick chart into a buffer
        buffer = BytesIO()
        mpf.plot(
            df,
            type="candle",
            mav=(50, 200),   # Moving averages
            volume=True,
            style="yahoo",
            savefig=buffer
        )

        # Display chart
        st.image(buffer)
    else:
        st.error("⚠️ No data found. Please check the symbol or try another.")
