import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy import stats

df = pd.read_csv("data/processed/student_performance_cleaned.csv")

#Predictors
X = df[
    [
        "study_hours",
        "attendance",
        "assignment_average",
        "sleep_hours",
        "social_media_hours"
    ]
]
#Target variable
Y = df["final_exam_score"]

#Intercept
X=sm.add_constant(X)
#Fitting the multiple regression model
model=sm.OLS(Y, X).fit()

#Calculate fitted values and residuals
predicted= model.fittedvalues
residuals= model.resid

#Displaying the residual statistics
print("RESIDUAL ANALYSIS")
print("=" * 50)

print("\nResidual Summary:")
print(residuals.describe().round(4))

print("\nLargest Absolute Residuals:")
largest_residuals = residuals.abs().nlargest(5).index

print(
    df.loc[largest_residuals, ["student_id", "final_exam_score"]]
    .assign(residual=residuals.loc[largest_residuals])
    .round(4)
)

#Creating diagnostic plots
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

#Residuals vs fitted values
axes[0].scatter(predicted, residuals, alpha=0.6)
axes[0].axhline(y=0, color="red", linestyle="--")
axes[0].set_title("Residuals vs Fitted Values")
axes[0].set_xlabel("Predicted Exam Scores")
axes[0].set_ylabel("Residuals")

#Residual distributions
axes[1].hist(residuals, bins=30, edgecolor="black")
axes[1].set_title("Distribution of Residuals")
axes[1].set_xlabel("Residuals")
axes[1].set_ylabel("Frequency")

#Normal Q-Q plot
stats.probplot(residuals, dist="norm", plot=axes[2])
axes[2].set_title("Normal Q-Q Plot")

plt.tight_layout()

#Investigating the unusual observations

print("\nINVESTIGATION OF UNUSUAL OBSERVATIONS")
print("=" * 50)

unusual_ids = [41, 81, 51]

investigation = df[
    df["student_id"].isin(unusual_ids)
].copy()

investigation["predicted_score"] = predicted.loc[
    investigation.index
]

investigation["residual"] = residuals.loc[
    investigation.index
]

print(
    investigation[
        [
            "student_id",
            "study_hours",
            "attendance",
            "assignment_average",
            "sleep_hours",
            "social_media_hours",
            "final_exam_score",
            "predicted_score",
            "residual"
        ]
    ].round(2)
)
#Influence Analysis using Cook's Distance
influence = model.get_influence()
cooks_distance = influence.cooks_distance[0]
df["cooks_distance"] = cooks_distance

#Investigation threshold
threshold = 4/len(df)

print("\nCook's Distance Analysis")
print("="*50)
print(f"Investigation threshold: {threshold:.4f}")
print("\nTop 5 Most Influential Observations:")

print(
    df.nlargest(5, "cooks_distance")[
        ["student_id", "cooks_distance"]
    ].round(4)
)

print("\nObservations above threshold:")

print(
    (df["cooks_distance"] > threshold).sum()
)
plt.show()