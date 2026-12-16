import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

st.title("Time Series Analysis")
df=pd.read_csv("Data/sensor_data.csv")
st.write(df.head(5))
fig,ax=plt.subplots()
ax=plt.plot(
   df['timestamp_seconds'].head(200),
    df['wheel_speed_m_s'].head(200),
    'r-',
    label='Wheel_Encoder'
) 
ax=plt.plot(
   df['timestamp_seconds'].head(200),
    df['imu_acceleration_m_s2'].head(200),
    'b-',
    label='IMU'
) 
ax=plt.plot(
   df['timestamp_seconds'].head(200),
    df['motor_temperature_C'].head(200),
    'g-',
    label='Motor_Temperature'
) 
ax=plt.plot(
   df['timestamp_seconds'].head(200),
    df['battery_voltage_V'].head(200),
    'y-',
    label='Battery_Voltage'
) 
st.pyplot(fig)