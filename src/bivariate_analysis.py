import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

#Variables that are compared aganst exam performance
variables=[
    "study_hours",
    "attendance",
    "assignment_average",
    "sleep_hours",
    "social_media_hours"
]
#Creating scatter plots
fig, axes = plt.subplots(2, 3, figsize=(16, 10))

axes = axes.flatten()

for i, column in enumerate(variables):

    sns.scatterplot(
        data=df,
        x=column,
        y="final_exam_score",
        ax=axes[i]
    )

    axes[i].set_title(
        f"{column.replace('_', ' ').title()} vs Final Exam Score"
    )

    axes[i].set_xlabel(column.replace("_", " ").title())
    axes[i].set_ylabel("Final Exam Score")

#Removing the unused sixth plot
fig.delaxes(axes[5])

plt.tight_layout()
plt.show()
