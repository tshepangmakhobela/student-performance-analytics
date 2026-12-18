import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

df =pd.read_csv("data/processed/student_performance_cleaned.csv")

#Defining the variables
X=df["study_hours"]
Y=df["final_exam_score"]

#Performing the simple linear regression
regression = linregress(X, Y)

#Extracting model results
slope = regression.slope
intercept = regression.intercept
r_squared=regression.rvalue**2
p_value=regression.pvalue

#Calculating predicted exam scores
predicted_scores = intercept + (slope*X)

#Results
print("Simple Linear Regression")
print("="*45)

print(f"Slope: {slope:.4f}")
print(f"Intercept: {intercept:.4f}")
print(f"R-squared: {r_squared:.4f}")
print(f"P-value: {p_value:.3e}")

print("\nRegression Equation:")
print(f"Exam Score = {intercept:.2f} + ({slope:.2f} × Study Hours)")

#Visualising the regression model
plt.figure(figsize=(10, 6))

plt.scatter(X, Y, alpha=0.6, label="Actual exam scores")
plt.plot(X, predicted_scores, color="red", label="Regression line")

plt.title("Study Hours vs Final Exam Score")
plt.xlabel("Study Hours")
plt.ylabel("Final Exam Score")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()