import pandas as pd
 
df = pd.read_csv("data/interim/student_performance_messy.csv")

print("Data Quality Inspection")

#Inspecting invalid age values
print("\n1. Invalid age values:") 
print(df[df['age'] > 100])

#Inspecting invalid attendance
print("\n2. Invalid attendance values:")
print(df[(df["attendance"]<0) | (df["attendance"]>100)])

#Inspecting invalid examination scores
print("\n3. Invalid examination scores:")
print(df[(df["final_exam_score"]<0) | (df["final_exam_score"]>100)])

#Inspecting invalid study hours
print("\n4. Invalid study hours values:")
print(df[df["study_hours"] > 10])

#Inspecting unusual social media hours
print("\n5. Unusual social media hours:")
print(df[df["social_media_hours"] > 10])

#Detect outliers using the IQR method
print("\n6. IQR OUTLIER INVESTIGATION")

columns_to_check = [
    "study_hours",
    "social_media_hours"
]

for column in columns_to_check:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print(f"\nColumn: {column}")
    print("Lower bound:", round(lower_bound, 2))
    print("Upper bound:", round(upper_bound, 2))
    print("Number of outliers:", len(outliers))

    print(outliers[["student_id", column]])