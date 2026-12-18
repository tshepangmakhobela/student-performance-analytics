import pandas as pd

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

print("Final Dataset Validation")

#Checking Dimensions
print("\nDimensions:")
print(df.shape)

#Checking missiiiiiing values
print("\nMissing values:")
print(df.isnull().sum())

#Checking Duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

#Checking valid ranges
print("\nRange validation:")
checks={
    "age":(16,100),
    "study_hours": (0, 24),
    "attendance": (0, 100),
    "assignment_average": (0, 100),
    "sleep_hours": (0, 24),
    "social_media_hours": (0, 24),
    "final_exam_score": (0, 100)
}
for column, (low, high)in checks.items():
    valid=df[column].between(low, high).all()
    print(f"{column}: {"Pass" if valid else "Fail"}")
    
print("\nValidation completed successfully.")