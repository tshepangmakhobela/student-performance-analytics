import pandas as pd
import numpy as np
from pathlib import Path

df = pd.read_csv("data/raw/student_performance.csv") #The original dataset

#Missing values 
df.loc[10, "study_hours"] = np.nan
df.loc[20, "attendance"] = np.nan
df.loc[30, "sleep_hours"] = np.nan

#Duplicate values
df = pd.concat([df, df.iloc[[5]]], ignore_index=True)

#Outliers
df.loc[40,"study_hours"]=16
df.loc[50,"social_media_hours"]=15

#Invalid values
df.loc[60,"age"]= 150
df.loc[70,"attendance"]= 120
df.loc[80,"final_exam_score"]= -5

#Fake output
Path("data/interim").mkdir(parents=True, exist_ok=True)

#Save dataset
df.to_csv("data/interim/student_performance_messy.csv", index=False)

print("Messy dataset created successfully!")

print("\nDataset dimensions:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())     

print("\nDataset saved in data/interim/")