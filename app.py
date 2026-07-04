import pandas as pd
import yfinance as yf
import streamlit as st
from datetime import date

# Page configuration
st.set_page_config(page_title="Dynamic Stock Price App", layout="wide")

st.write("""
# Interactive Stock Price App
Visualize the stock **closing price** and **volume** for any major company!
""")

# --- SIDEBAR CONTROLS ---
st.sidebar.header("User Input Parameters")

# Popular default tickers, but users can type their own
ticker_list = ['GOOGL', 'AAPL', 'MSFT', 'TSLA', 'NVDA', 'AMZN', 'NFLX']
selected_ticker = st.sidebar.selectbox("Select Stock Ticker", ticker_list)

# Alternatively, let them type a custom one
custom_ticker = st.sidebar.text_input("Or type a custom ticker (e.g., META, AMD):").upper()
if custom_ticker:
    tickerSymbol = custom_ticker
else:
    tickerSymbol = selected_ticker

# Date Pickers
start_date = st.sidebar.date_input("Start Date", date(2015, 1, 1))
end_date = st.sidebar.date_input("End Date", date.today())

# --- FETCH DATA ---
if start_date > end_date:
    st.error("Error: End Date must fall after Start Date.")
else:
    # Get data on this ticker
    tickerData = yf.Ticker(tickerSymbol)
    
    # Get the historical prices for this ticker
    tickerDf = tickerData.history(period='1d', start=start_date, end=end_date)

    if tickerDf.empty:
        st.warning(f"No data found for ticker '{tickerSymbol}'. Please check the symbol and try again.")
    else:
        # --- DISPLAY CHARTS ---
        st.subheader(f"Data for **{tickerSymbol}** from {start_date} to {end_date}")
        
        st.write("### Closing Price ($)")
        st.line_chart(tickerDf.Close)
        
        st.write("### Trading Volume")
        st.line_chart(tickerDf.Volume)