import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

st.title("Time Series Analysis")
df=pd.read_csv("Data/sensor_data.csv")
st.write(df.head(5))
fig,ax=plt.subplots()
ax=plt.plot(
    df['timestamp_seconds'].head(500),
    df['wheel_speed_m_s'].head(500),
    'r-',
)
st.pyplot(fig)