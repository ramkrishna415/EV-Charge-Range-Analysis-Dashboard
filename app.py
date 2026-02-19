
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="EV Charge & Range Analysis", layout="wide")

st.title("🚗 Electric Vehicle Charge and Range Analysis Dashboard")
st.subheader("Developed by Ramkrishna Upadhyay")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("ev_data.csv")

df = load_data()

st.subheader("Dataset Preview")
st.dataframe(df.head())

# KPI Section
col1, col2, col3 = st.columns(3)
col1.metric("Total Vehicles", len(df))
col2.metric("Average Range (km)", round(df["Range_km"].mean(), 2))
col3.metric("Average Battery Capacity (kWh)", round(df["Battery_kWh"].mean(), 2))

st.divider()

# Bar Chart - State wise EV count
st.subheader("State Wise EV Count")
state_counts = df["State"].value_counts()

plt.figure()
plt.bar(state_counts.index, state_counts.values)
plt.xticks(rotation=45)
st.pyplot(plt)

# Scatter Plot - Battery vs Range
st.subheader("Battery Capacity vs Range")
plt.figure()
plt.scatter(df["Battery_kWh"], df["Range_km"])
plt.xlabel("Battery Capacity (kWh)")
plt.ylabel("Range (km)")
st.pyplot(plt)

st.subheader("Charging Time Distribution")

plt.figure()
plt.hist(df["Charging_Time_hr"], bins=5)
plt.xlabel("Charging Time (hours)")
plt.ylabel("Number of Vehicles")
st.pyplot(plt)
