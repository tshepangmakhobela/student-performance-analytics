import pandas as pd

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

print("Exploratory Data Analysis (EDA)")
print("=" *40)

#Dataset Info
print("\n1. Dataset Information:")
print(df.info())

#Descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe().T.round(2))

#Median values
print("\nMedian values:")
print(df.median(numeric_only=True).round(2))