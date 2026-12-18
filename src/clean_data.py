import pandas as pd
import numpy as np
from pathlib import Path

df = pd.read_csv("data/interim/student_performance_messy.csv")

print("Starting Data Cleaning")
print("Original dimensions:",df.shape)

#Removing duplicate records
duplicates=df.duplicated().sum()
df = df.drop_duplicates()

print("\nDuplicates removed:", duplicates)

#Defining the valid ranges
valid_ranges ={
    "age": (16, 100),
    "study_hours":(0, 24),
    "attendance":(0, 100),
    "assignment_average":(0, 100),
    "sleep_hours":(0, 24),
    "social_media_hours":(0, 24),
    "final_exam_score":(0, 100)
}
#Identify and replace invalid values
for column,(lower, upper) in valid_ranges.items():
    
    invalid =((df[column]<lower)|(df[column]>upper))
    print(f"{column}:{invalid.sum()} invalid values")
    df.loc[invalid, column] =np.nan
    
#Handling missing values with median imputation
numeric_columns = list(valid_ranges.keys())

for column in numeric_columns:
    missing = df[column].isnull().sum()
    if missing > 0:
        median_value = df[column].median()
        df[column] =df[column].fillna(median_value)
        print(f"filled {missing} missing values in "
              f"{column} using median: {median_value:.2f}")
        
#Inspecting outliers using IQR
print("\nOutlier Inspection")
for column in ["study_hours","social_media_hours"]:
    Q1=df[column].quantile(0.25)
    Q3=df[column].quantile(0.75)
    IQR=Q3-Q1
    lower_bound=Q1-1.5*IQR
    upper_bound=Q3+1.5*IQR
    
    outliers = df[
        (df[column]<lower_bound)|
        (df[column]>upper_bound)
    ]
    print(f"{column}: {len(outliers)} potential outliers retained")
    
    #Validate Clean Dataset
    print("\nFinal Data Quality Check")
    print("Dimensions:",df.shape)
    
    print("\nMissing values:")
    print(df.isnull().sum())
    
    print("\nDuplicate records:")
    print(df.duplicated().sum())
    
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    
    df.to_csv(
        "data/processed/student_performance_cleaned.csv",
        index=False
    )
    print("\nCleaned dataset saved successfully.")