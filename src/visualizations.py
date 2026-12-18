import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("outputs/figures", exist_ok=True)

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

#Setting the visuals style
sns.set_theme(style="whitegrid")
print("Dataset loaded successfully.")

#1.Study hours vs Final exam scores
plt.figure(figsize=(10, 6))
sns.regplot(
    data=df,
    x="study_hours",
    y="final_exam_score",
    scatter_kws={"alpha":0.6},
    line_kws={"color":"blue"}
)
plt.title(
    "The Relationship Between Study Hours and Exam Scores.",
    fontsize=14
)

plt.xlabel("Study Hours")
plt.ylabel("Final Exam Score")

plt.tight_layout()
plt.savefig(
    "outputs/figures/study_hours_vs_exam_score.png",
    dpi=300,
    bbox_inches="tight"
)


#2. Correlation Heatmap
correlation_matrix = df.corr(numeric_only=True)
plt.figure(figsize=(12, 8))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)
plt.title("Correlation Heatmap ofthe Student Performance Variables")
plt.tight_layout()
plt.savefig(
    "outputs/figures/correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)


#3. Model Performance Comparison

metrics = ["MAE", "RMSE", "R-squared"]

simple_model = [4.2500, 5.3034, 0.6378]
multiple_model = [0.4611, 1.6038, 0.9669]

comparison = pd.DataFrame({
    "Metric": metrics * 2,
    "Score": simple_model + multiple_model,
    "Model": (
        ["Simple Linear Regression"] * 3
        + ["Multiple Linear Regression"] * 3
    )
})

plt.figure(figsize=(10, 6))

sns.barplot(
    data=comparison,
    x="Metric",
    y="Score",
    hue="Model"
)

plt.title("Comparison of Regression Model Performance")
plt.xlabel("Evaluation Metrics")
plt.ylabel("Metric Value")

plt.tight_layout()
plt.savefig(
    "outputs/figures/model_performance_comparison.png",
    dpi=300,
    bbox_inches="tight"
)


#4. Actual vs Predicted Exam Scores
import statsmodels.api as sm

X =df[
    [
        "study_hours",
        "attendance",
        "assignment_average",
        "sleep_hours",
        "social_media_hours"
    ]
]
Y= df["final_exam_score"]
X = sm.add_constant(X)

model = sm.OLS(Y, X).fit()


predictions = model.predict(X)

plt.figure(figsize=(9, 6))

sns.scatterplot(
    x=Y,
    y=predictions,
    alpha=0.6
)

plt.plot(
    [Y.min(), Y.max()],
    [Y.min(), Y.max()],
    color="red",
    linestyle="--"
)

plt.title("Actual vs Predicted Exam Scores")
plt.xlabel("Actual Exam Scores")
plt.ylabel("Predicted Exam Scores")

plt.tight_layout()
plt.savefig(
    "outputs/figures/actual_vs_predicted.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()