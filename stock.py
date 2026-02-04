import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Stock Market Dashboard", layout="wide")

st.title("📊 Stock Market Live Style Dashboard")

uploaded_file = st.file_uploader("Upload Stock Market CSV", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.subheader("📄 Market Data")
    st.dataframe(data)

    
    data["LastPrice"] = pd.to_numeric(data["LastPrice"], errors="coerce")
    data["ChangePercent"] = pd.to_numeric(data["ChangePercent"], errors="coerce")
    data["Volume"] = pd.to_numeric(data["Volume"], errors="coerce")
    data = data.dropna()

    
    col1, col2, col3 = st.columns(3)
    col1.metric("📈 Highest Price", f"₹{data['LastPrice'].max():,.2f}")
    col2.metric("📉 Lowest Price", f"₹{data['LastPrice'].min():,.2f}")
    col3.metric("🔄 Avg Change %", f"{data['ChangePercent'].mean():.2f}%")

    
    st.subheader("🔍 Filter by Company")
    selected_company = st.selectbox("Select Company", data["Company"])
    company_data = data[data["Company"] == selected_company]

    st.write(company_data)

    
    st.subheader("💰 Stock Prices Comparison")
    fig1, ax1 = plt.subplots()
    ax1.bar(data["Symbol"], data["LastPrice"])
    ax1.set_xlabel("Stock Symbol")
    ax1.set_ylabel("Last Price")
    plt.xticks(rotation=45)
    st.pyplot(fig1)

    
    st.subheader("📦 Trading Volume Comparison")
    fig2, ax2 = plt.subplots()
    ax2.bar(data["Symbol"], data["Volume"])
    ax2.set_xlabel("Stock Symbol")
    ax2.set_ylabel("Volume")
    plt.xticks(rotation=45)
    st.pyplot(fig2)

    
    st.subheader("🚀 Top Gainers")
    st.dataframe(data.sort_values(by="ChangePercent", ascending=False).head(5))

    st.subheader("🔻 Top Losers")
    st.dataframe(data.sort_values(by="ChangePercent").head(5))

else:
    st.info("👆 Upload your stock CSV file to start dashboard")
