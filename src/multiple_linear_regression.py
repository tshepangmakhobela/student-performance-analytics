import pandas as pd
import statsmodels.api as sm

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

#Selecting the independent variables
X = df [
    [
"study_hours",
"attendance",
"assignment_average",
"sleep_hours",
"social_media_hours"
    ]
]

#Selecting the dependent variable
Y = df["final_exam_score"]

#Adding an intercept
X = sm.add_constant(X)

#Fitting the multiple linear regression model
model=sm.OLS(Y, X).fit()

#Display results
print("Multiple Linear Regression")
print("="*55)

print(model.summary())
