#Note: We are using Histograms for visualization
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/processed/student_performance_cleaned.csv")
print("Univariate Analysis")

#Variables to analyse
columns =[
    "age",
    "study_hours",
    "attendance",
    "assignment_average",
    "sleep_hours",
    "social_media_hours",
    "final_exam_score"
]
#Output folder
os.makedirs("reports/figures", exist_ok=True)
#Histogram Layout
fig, axes = plt.subplots(4, 2, figsize=(14, 16),constrained_layout=True)

axes = axes.flatten()

#Generating histograms
for i, column in enumerate(columns):
    axes[i].hist(df[column], bins=20, color='pink', edgecolor='black')
    
    axes[i].set_title(f"Distribution of {column}")
    axes[i].set_xlabel(column)
    axes[i].set_ylabel("Frequency")
    
#Removing the unused subplot
fig.delaxes(axes[7])
plt.savefig("reports/figures/univariate_distributions.png", dpi=300)
plt.show()

print("Histograms generated successfully.")