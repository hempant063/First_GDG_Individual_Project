import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

st.title("Time Series Analysis")
df=pd.read_csv("Data/sensor_data.csv")
st.write(df.head(5))
fig,ax=plt.subplots()
ax.plot(
   df['timestamp_seconds'].head(400),
    df['wheel_speed_m_s'].head(400),
    'r-',
    label='Wheel_Encoder'
) 
ax.set_title("Wheel Encoder time series")
ax.set_xlabel("Time")
ax.set_ylabel("Wheel Encoder readings")
ax.legend()
fig2,ax2=plt.subplots()
ax2.plot(
   df['timestamp_seconds'].head(400),
    df['imu_acceleration_m_s2'].head(400),
    'b-',
    label='IMU'
) 
ax2.set_title("IMU time series")
ax2.set_xlabel("Time")
ax2.set_ylabel("IMU readings")
ax2.legend()
fig3,ax3=plt.subplots()
ax3.plot(
   df['timestamp_seconds'].head(400),
    df['motor_temperature_C'].head(400),
    'g-',
    label='Motor_Temperature'
) 
ax3.set_title("Motor Temperature time series")
ax3.set_xlabel("Time")
ax3.set_ylabel("Motor Temperature readings")
ax3.legend()
fig4,ax4=plt.subplots()
ax4.plot(
   df['timestamp_seconds'].head(400),
    df['battery_voltage_V'].head(400),
    'y-',
    label='Battery_Voltage'
) 
ax4.set_title("Battery Voltage time series")
ax4.set_xlabel("Time")
ax4.set_ylabel("Battery Voltage readings")
ax4.legend()
st.pyplot(fig)
st.pyplot(fig2)
st.pyplot(fig3)
st.pyplot(fig4)