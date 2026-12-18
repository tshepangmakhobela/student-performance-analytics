import pandas as pd
import numpy as np

np.random.seed # random seed reproducibility

number_of_students = 500 # number of students to generate data for
data = {
"student_id": range(1, number_of_students + 1),
"age": np.random.randint(18, 31, number_of_students),
"study_hours": np.round(np.random.uniform(0.5, 8, number_of_students),2),
"attendance": np.round(np.random.uniform(45,100, number_of_students),2),
"assignment_average": np.round(np.random.uniform(35,100,number_of_students),2),
"sleep_hours": np.round( np.random.uniform(4, 9, number_of_students),2),
"social_media_hours": np.round( np.random.uniform(0.5,8,number_of_students),2),
}

#Calculating final examinations scores
noise=np.random.normal(0,7,number_of_students)

final_score =(
    10 + data["study_hours"]*3.5
    + data["attendance"]*0.18
    + data["assignment_average"]*0.20
    + data["sleep_hours"]* 0.8
    - data["social_media_hours"]*0.6
    )
data["final_exam_score"] = np.round(
    np.clip(final_score, 0, 100),2
)

#Dataframe
df = pd.DataFrame(data)

df.to_csv("data/raw/student_performance.csv",index=False)

#Displaying the dataset info
print("Dataset genrated successfully!")
print("\nFirst 5 records:")
print(df.head())

print("\nDataset Dimensions:")
print(df.shape)

print("Dataset_Information:")
print(df.info())

print("\nStats summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())