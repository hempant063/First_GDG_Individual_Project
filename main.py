#Importing the modules

import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
from scipy.stats import zscore

#Setting up the dataset and website
st.title("Time Series Analysis")
df=pd.read_csv("Data/sensor_data.csv")
st.write(df.head(5))




#Describing the pattern in data using statistical tools
sensor_columns=[
    'wheel_speed_m_s',
    'imu_acceleration_m_s2',
    'motor_temperature_C',
    'battery_voltage_V'
]
stats=df[sensor_columns].describe()
st.subheader("Sensor data relationships")
st.write(stats)

#finding rolling average
for col in sensor_columns:
    df[f"{col}_rolling_average"]=(
        df[col].rolling(window=20).mean()
    )

#finding rolling standard deviation
for col in sensor_columns:
    df[f"{col}_rolling_deviation"]=(
        df[col].rolling(window=20).std()
    )



#anomany detection

#making a dataset with some outliers
df.loc[250:252,
    'wheel_speed_m_s',
]=1
df.loc[250:252,
    'imu_acceleration_m_s2',
]=2
df.loc[250:252,
    'motor_temperature_C',
]=35
df.loc[250:252,
    'battery_voltage_V'
]=12.56

#finding the outlier using z_score
for col in sensor_columns:
    df[f'{col}_Zscore']= zscore(df[col])

faulty_dataset=pd.DataFrame()
for col in sensor_columns:
    faulty_dataset=df[df[f'{col}_Zscore']>1.9]


st.write(df)
#Plotting the sensor vs time graph
fig,ax=plt.subplots()
ax.plot(
    df['timestamp_seconds'].head(400),
    df['wheel_speed_m_s'].head(400),
    color='#F4A6A6',
    linestyle='-',
    label='Wheel_Encoder'
) 
ax.plot(
    df['timestamp_seconds'].head(400),
    df['wheel_speed_m_s_rolling_average'].head(400),
    'r--',
    label='Rolling Average'
)

ax.scatter(
    faulty_dataset['timestamp_seconds'].head(400),
    faulty_dataset['wheel_speed_m_s'].head(400),
    color='r',
    label='Zscore Outliers'
)

ax.set_title("Wheel Encoder time series")
ax.set_xlabel("Time")
ax.set_ylabel("Wheel Encoder readings")
fig2,ax2=plt.subplots()
ax2.plot(
   df['timestamp_seconds'].head(400),
    df['imu_acceleration_m_s2'].head(400),
    color='#A6C8F4',
    linestyle='-',
    label='IMU'
) 
ax2.plot(
    df['timestamp_seconds'].head(400),
    df['imu_acceleration_m_s2_rolling_average'].head(400),
    'b--',
    label='Rolling Average'
)
ax2.scatter(
    faulty_dataset['timestamp_seconds'].head(400),
    faulty_dataset['imu_acceleration_m_s2'].head(400),
    color='b',
    label='Zscore Outliers'
)

ax2.set_title("IMU time series")
ax2.set_xlabel("Time")
ax2.set_ylabel("IMU readings")
ax2.legend()
fig3,ax3=plt.subplots()
ax3.plot(
    df['timestamp_seconds'].head(400),
    df['motor_temperature_C'].head(400),
    color='#A6E4B8',
    linestyle='-',
    label='Motor_Temperature'
) 
ax3.plot(
    df['timestamp_seconds'].head(400),
    df['motor_temperature_C_rolling_average'].head(400),
    'g--',
    label='Rolling Average'
)
ax3.scatter(
    faulty_dataset['timestamp_seconds'].head(400),
    faulty_dataset['motor_temperature_C'].head(400),
    color='g',
    label='Zscore Outliers'
)

ax3.set_title("Motor Temperature time series")
ax3.set_xlabel("Time")
ax3.set_ylabel("Motor Temperature readings")
ax3.legend()
fig4,ax4=plt.subplots()
ax4.plot(
    df['timestamp_seconds'].head(400),
    df['battery_voltage_V'].head(400),
    color='#F7E69C',
    linestyle='-',
    label='Battery_Voltage'
) 
ax4.plot(
    df['timestamp_seconds'].head(400),
    df['battery_voltage_V_rolling_average'].head(400),
    'y--',
    label='Rolling Average'
)
ax4.scatter(
    faulty_dataset['timestamp_seconds'].head(400),
    faulty_dataset['battery_voltage_V'].head(400),
    color='y',
    label='Zscore Outliers'
)

ax4.set_title("Battery Voltage time series")
ax4.set_xlabel("Time")
ax4.set_ylabel("Battery Voltage readings")
ax4.legend()

#finding the outlier using InterQuartile Range
IQR=pd.DataFrame()
for col in sensor_columns:
    if (col=='wheel_speed_m_s'):
        q3=df[col].quantile(0.75)
        q1=df[col].quantile(0.25)
        iqr=q3-q1
        l=q1-0.01*iqr
        u=q3-0.01*iqr
        IQR=faulty_dataset[(faulty_dataset[col]<u) | (faulty_dataset[col]>l)]

        ax.scatter(
            IQR['timestamp_seconds'].head(400),
            IQR[f'{col}'].head(400),
            color='b',
            label='IQR Outliers'
        )
ax.legend()

st.subheader("Smoothing of the reading values")
st.pyplot(fig)
st.pyplot(fig2)
st.pyplot(fig3)
st.pyplot(fig4)

st.subheader("Correlation between sensors")
#finding correlation between the sensor data
correlation=df[sensor_columns].corr()
st.write(correlation)

#Heatmap of correlation
fig5,ax5=plt.subplots()
ax5.imshow(correlation)

st.pyplot(fig5)

#I am going to detect outliers using interquartile range method
#as the Zscore shifts towards the outliers because of the average
#after that I will try to detect if the outliers are actually faults or
#just a physical event by comparing the readings of multiple sensors
#with the help of correlation

