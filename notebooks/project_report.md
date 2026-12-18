Student Performance Analytics

1. Introduction.

This project investigates the relationship between student's study habits and academic performance. The main objective was to examine how different student-related factors relate to final examination scores using statistical analysis and regression modelling.

The project used a synthetic dataset containing 500 student records and eight variables. The analysis focused on five independent variables:

- Study hours.
- Class attendance.
- Assignment average.
- Sleep hours.
- Social media hours.

The dependent variable was the final examination score.

The project also aimed to demonstrate the use of data cleaning, exploratory data analysis, statistical testing, regression modelling and data visualisation in a practical analytics workflow.

2. Dataset Description

The dataset contained 500 student records and 8 columns:

Variables 

student_id - Unique student identifier.
age - Student age.
study_hours - Hours spent studying.
attendance - Class attendance percentage.
assignment_average - Average assignment score.
sleep_hours - Hours spent sleeping.
social_media_hours - Hours spent on social media.
final_exam_score - Final examination score.

NB: The dataset was synthetically generated for this project. It does not contain actual university student records.

3. Data Cleaning and Preprocessing.

The original dataset was modified to introduce data quality issues for cleaning practice. These included missing values, duplicate records, invalid values and potential outliers.

The cleaning process involved:

1. Identifying and removing duplicate records.
2. Identifying invalid values outside acceptable ranges.
3. Replacing invalid values with missing values.
4. Filling missing numerical values using the median.
5. Investigating potential outliers using the Interquartile Range (IQR) method.
6. Validating the cleaned dataset.

The original dataset contained 500 records. After introducing data issues, it contained 501 records due to duplication.

Following cleaning and preprocessing:

- 1 duplicate record was removed.
- Invalid age, attendance and examination score values were identified.
- Missing numerical values were handled using median imputation.
- 2 potential outliers were retained for further investigation.
- The final dataset contained 500 records and eight columns.
- No missing values or duplicate records remained.

All range validation checks passed.

4. Exploratory Data Analysis (EDA).

Exploratory Data Analysis was performed to understand the dataset's structure, distributions and relationships between variables.

4.1 Univariate Analysis.

Univariate analysis was used to examine individual variables through descriptive statistics and histograms.

This helped identify the distributions of student characteristics and examination scores, as well as unusual observations that required further investigation.

4.2 Bivariate Analysis.

Bivariate analysis examined the relationship between each independent variable and final examination scores.

The scatter plots indicated:

- Study hours showed a strong positive visual relationship with examination scores.
- Attendance showed a weaker positive relationship.
- Assignment averages showed a positive relationship.
- Sleep hours showed no clear visual relationship.
- Social media hours showed no clear visual relationship.

4.3 Correlation Analysis.

Pearson correlation was used to measure the strength and direction of linear relationships between the variables.

The correlations with final examination scores were:

Study hours = 0.80 
Assignment average = 0.43 
Attendance = 0.34 
Sleep hours = 0.05 
Age = 0.00 
Student ID = 0.00 
Social media hours = -0.14

Study hours had the strongest positive correlation with final examination scores. Assignment averages and attendance also showed positive relationships.

Sleep hours had a correlation close to zero, while social media hours showed a weak negative correlation.

5. Statistical Analysis and Modelling.

5.1 Pearson Correlation Significance Test.

A Pearson correlation significance test was conducted to determine whether the relationship between study hours and final examination scores was statistically significant.

The hypotheses were:

- Null hypothesis (H0): There is no linear correlation between study hours and final examination scores.
- Alternative hypothesis (H1): There is a linear correlation between study hours and final examination scores.

The results were:

- Pearson correlation coefficient: 0.7986
- P-value: less than 0.001
- Significance level: 0.05

Since the p-value was below the significance level, the null hypothesis was rejected.

This indicated a statistically significant positive linear association between study hours and final examination scores within the synthetic dataset.

5.2 Simple Linear Regression (SLR)

Simple Linear Regression was used to examine how study hours alone could predict final examination scores.

The regression equation was:

Exam Score = 40.36 + (3.23 × Study Hours)

Model results:

- Slope: 3.2315
- Intercept: 40.3582
- R-squared: 0.6378
- P-value: 6.935 × 10^-112

The slope suggests that each additional study hour was associated with an estimated increase of approximately 3.23 examination points.

The R-squared value indicated that approximately 63.78% of the variation in examination scores was explained by study hours in this fitted model.

5.3 Multiple Linear Regression (MLR).

Multiple Linear Regression was used to examine the combined relationship between five independent variables and final examination scores.

The predictors were:

- Study hours.
- Attendance.
- Assignment average.
- Sleep hours.
- Social media hours.

The model produced the following results:

- R-squared: 0.967
- Adjusted R-squared: 0.967
- F-statistic: 2883

The model showed a strong fit to the available dataset.

The estimated coefficients indicated positive relationships for study hours, attendance, assignment averages and sleep hours, while social media hours had a negative coefficient when the other predictors were held constant.

These coefficients represent adjusted associations, not proof of causal effects.

6. Model Evaluation.

The Simple Linear Regression and Multiple Linear Regression models were evaluated using three performance metrics:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared

The results were:

Metric          Simple Linear Regression            Multiple Linear Regression 

MAE             4.2500                              0.4611 
RMSE            5.3034                              1.6038 
R-squared       0.6378                              0.9669 

The Multiple Linear Regression model achieved lower MAE and RMSE values and a higher R-squared value than the Simple Linear Regression model.

This indicated that the multiple regression model fitted the available training dataset better according to these metrics, however, both models were evaluated on the same observations used for fitting, therefore their performance on unseen data has not yet been established.

7. Residual Analysis and Influential Observations.

Residual analysis was conducted to examine the differences between actual and predicted examination scores.

The analysis included:

- Residual summary statistics.
- Residuals versus fitted values.
- Residual histogram.
- Normal Q-Q plot.
- Cook's Distance.

Cook's Distance identified three observations above the commonly used screening threshold of 4/n:

Student ID      Cook's Distance

41              5.8411 
51              0.1230 
81              0.0905 

These observations were considered influential because they had a substantial effect on the fitted regression model.

The results highlighted the importance of investigating unusual observations and checking model assumptions before interpreting regression results.

8. Data Visualisation.

Four main visualisations were produced and saved in the `outputs/figures/` directory:

1. `study_hours_vs_exam_score.png` : illustrates the relationship between study hours and examination scores.
2. `correlation_heatmap.png` : displays correlations between the numerical variables.
3. `model_performance_comparison.png` : compares the evaluation metrics of the two regression models.
4. `actual_vs_predicted.png` : compares actual examination scores with predicted scores from the multiple regression model.

These visualisations helped communicate the statistical findings and model performance.

9. Recommendations

Based on the findings of this project, students should be encouraged to prioritise their study time and develop consistent study habits.

They should also complete and submit assignments on time and attend classes regularly. These variables showed positive relationships with final examination scores, suggesting that study habits, assignment performance and class attendance are important factors to investigate when supporting academic performance.

Universities could support students by providing study-planning resources, academic support programmes and interventions that encourage consistent class attendance and assignment completion.

However, these recommendations should be further evaluated using real student data to establish whether the observed relationships also occur in actual university settings.

10. Project Limitations

The project had several limitations:

1. Synthetic dataset: The project used synthetically generated data rather than real student records. Therefore, the findings may not accurately represent the academic experiences of university students.

2. Sample size: The dataset contained 500 student records, which may not adequately represent the wider student population.

3. Model evaluation: The regression models were evaluated using the same dataset used for training. Testing on unseen data would provide a more reliable assessment of their ability to generalise to new observations.

4. Influential observations: Residual analysis and Cook's Distance identified three influential observations that may have affected the regression model's results.

11. Conclusion

This project investigated university student performance by examining the relationship between five variables: study hours, class attendance, social media usage, assignment averages and sleep hours, against final examination scores.

The analysis revealed that study hours had the strongest positive correlation with final examination scores, followed by assignment averages and attendance. Sleep hours showed almost no linear correlation, while social media hours showed a weak negative correlation.

The project demonstrated how statistical analysis, correlation and regression models can be used to investigate relationships and evaluate predictive performance. It also highlighted the importance of data quality, model evaluation and testing models on unseen data.

Since the dataset was synthetic, further research using real university student data would be necessary to validate these findings.


12. Technologies and Libraries Used:

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels

13. Project Structure

The project was organised into separate directories for raw data, interim data, processed data, source code, notebooks and visualisation outputs to maintain a structured and reproducible workflow.