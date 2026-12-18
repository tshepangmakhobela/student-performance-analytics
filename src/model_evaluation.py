import pandas as pd
import numpy as np
import statsmodels.api as sm
from scipy.stats import linregress

df = pd.read_csv("data/processed/student_performance_cleaned.csv")
actual = df["final_exam_score"]

#Model 1: Simple linear regression
X_simple=df["study_hours"]
simple_model=linregress(X_simple, actual)

simple_predictions=(
    simple_model.intercept+simple_model.slope*X_simple
)

#Model 2: Multiple linear regression
X_multiple=df[
    [
        "study_hours",
        "attendance",
        "assignment_average",
        "sleep_hours",
        "social_media_hours"
    ]
]
X_multiple=sm.add_constant(X_multiple)
multiple_model = sm.OLS(actual, X_multiple).fit()
multiple_predictions = multiple_model.predict(X_multiple)

#Evaluation function
def evaluate_model(actual, predicted, model_name, r_squared):
    mae = np.mean(np.abs(actual - predicted))
    rmse = np.sqrt(np.mean((actual - predicted) ** 2))

    print(f"\n{model_name}")
    print("-" * 40)
    print(f"MAE: {mae:.4f}")
    print(f"RMSE: {rmse:.4f}")
    print(f"R-squared: {r_squared:.4f}")

#Evaluating both models
print("Model Performance Evaluation")
print("=" * 45)

evaluate_model(
    actual,
    simple_predictions,
    "Simple Linear Regression",
    simple_model.rvalue ** 2
)

evaluate_model(
    actual,
    multiple_predictions,
    "Multiple Linear Regression",
    multiple_model.rsquared
)

