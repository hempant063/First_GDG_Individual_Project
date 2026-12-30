**Updates on the project, (Using a md file for the first time)**

* I will try not to use AI generated code for this whole project, even if I won't be able to make this an ideal project, I will make sure whatever I code here, is coded by me.

### Day 1: What is the first problem I am trying to solve?

## Can I develop a machine learning system that monitors multiple sensor streams, detects abnormal behavior and gradual drift without requiring labeled training data, and dynamically estimates the reliability of each sensor?

### Day 2: I want my ML model to catch the faulty sensor readings.

1. I generated a csv file that mimics the data given by sensors by a rover that is moving in an environment and I want to try to represent the data using a graph in matplotlib.


### Day 3: Being honest, On the third day I understand the topic I am working on. Till now, it was just a problem statement that I could have told chatgpt to create a streamlit website for and learned some theory about it. But now, after writing the code myself and reading the problem statement repeatedly, I think I can visualize this problem.

1. I am learning about statistical tools to read the data for the unusual pattern and trying to implement those in my website in graphs


### Coming back after a day's break: So, now I understand that we need some statistical tools to find the changes in the data over time. Also, to find the relation between two or more sensors' data, to be able to find faults in one sensor's data. Along with that, I also understand that faults are different from fluctuations, I need to be able to distinguish the noise and actual faults in the sensors' data. My next topic is Anomaly detection.


### Using IQR to find the outliers
### after trying zscore, I feel like the averaging of outliers in data in zscore is a big problem as small errors can hide behind normal data in this approach, so I am going to use IQR to detect the outliers and after that I will need to declare it as outlier or a fault using the correlations between them, and that will end my this project as I have my internal exams to worry about.

### Seems like I need to learn about something called cusum as normal iqr or rolling iqr, both have problems to detect gradual drift, also zscore has the same problem

and I can then think about classifying outliers as faults and physical events

### Last day of the year: I need to use the correlation between sensors to identify and label an outlier as a fault or a physical event, and have to train a model to do that.
Seems like the work has just started on the last day, tommorow, I will wake up and continue working again.