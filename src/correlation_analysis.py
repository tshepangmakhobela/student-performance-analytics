import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

print("Correlation Analysis.")
print("="*40)

#Calculating Pearson Correlation Coefficient
correlation_matrix = df.corr(method="pearson")

#Displaying correlations matrix
print("\nCorrelation Matrix:")
print(correlation_matrix.round(2))

#Displaying correlations with final exam score
print("\nCorrelations with Final Exam Score:")
exam_correlation=correlation_matrix["final_exam_score"]

print(exam_correlation.sort_values(ascending=False).round(2))

#Correlation heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
)
plt.title("Student Performance Matrix")
plt.tight_layout()
plt.show()