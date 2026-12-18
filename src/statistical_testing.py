import pandas as pd
from scipy.stats import pearsonr

df = pd.read_csv("data/processed/student_performance_cleaned.csv")
print("Statistical Significance Testing.")
print("="*45)

#Selecting variables
study_hours=df["study_hours"]
exam_scores=df["final_exam_score"]

#Performing Pearson correlation test
correlation, p_value = pearsonr(study_hours, exam_scores)

#Significance level
alpha = 0.05

print("\nPearson Correlation Test")
print(f"Correlation coefficient: {correlation:.4f}")
print(f"P-value: {p_value:.6f}")
print(f"Significance level:{alpha}")

#Interpretation of results
if p_value < alpha:
    print("\nResult: Statistically significant")
    print("Reject the null hypothesis.")
else:
    print("\nResult: Not statistically significant")
    print("Fail to reject the null hypothesis.")

