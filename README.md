Student Performance Analytics.

Project Overview:

Student Performance Analytics is a data analytics project that investigates the relationship between student's study habits and academic performance.

The project examines how five factors; study hours, class attendance, assignment averages, sleep hours and social media usage, relate to student's final examination scores.

Using Python and statistical analysis techniques, the project explores patterns in the dataset, evaluates relationships between variables and builds regression models to examine predictive performance.

Project Type: Data Analytics. 
Programming Language: Python.  
Dataset: 500 synthetically generated student records. 
Main Focus: Exploratory Data Analysis, Statistical Analysis and Regression Modelling.

Research Question:

How do student's study habits and lifestyle factors relate to their final examination performance?

Project Objectives:

The project aimed to:

1. Generate and explore a structured dataset containing 500 synthetic student records.
2. Perform data inspection to identify missing values, duplicate records, invalid entries and potential outliers.
3. Clean, preprocess and validate the dataset to ensure data quality.
4. Conduct univariate analysis to understand individual variable distributions.
5. Perform bivariate analysis to investigate relationships between independent variables and final examination scores.
6. Conduct Pearson correlation analysis to measure the strength and direction of linear relationships.
7. Perform statistical significance testing to evaluate the relationship between study hours and final examination scores.
8. Develop a Simple Linear Regression model to investigate the predictive relationship between study hours and examination scores.
9. Develop a Multiple Linear Regression model using five independent variables.
10. Evaluate model performance using Mean Absolute Error (MAE), Root Mean Squared Error (RMSE) and R-squared.
11. Perform residual analysis and Cook's Distance analysis to investigate model errors and influential observations.
12. Create data visualisations to communicate patterns, correlations and model performance.
13. Develop evidence-based recommendations while acknowledging the limitations of synthetic data.

Dataset Description:

The project uses a synthetically generated dataset containing 500 student records and eight variables.

Dataset Variables:

- student_id = Unique student identifier.
- age = Student age.
- study_hours = Hours spent studying.
- attendance = Class attendance percentage.
- assignment_average = Average assignment score.
- sleep_hours = Hours spent sleeping.
- social_media_hours = Hours spent on social media.
- final_exam_score = Final examination score.

Dataset Source:

The dataset was generated using Python, NumPy and Pandas for educational and analytical purposes. It does not contain real student records.

The synthetic dataset allowed the project to demonstrate data generation, data cleaning, statistical analysis and regression modelling in a controlled environment.

Technologies and Libraries:

The project was developed using the following technologies and Python libraries:

Technology / Library       Purpose 

Python                     Main programming language.
Pandas                     Data manipulation and analysis.
NumPy                      Numerical operations and synthetic data generation |
Matplotlib                 Data visualisation.
Seaborn                    Statistical visualisation.
SciPy                      Statistical testing and correlation analysis.
Statsmodels                Statistical modelling and regression analysis.
Visual Studio Code         Development environment.
Git                        Version control.

Development Environment:

- Python 3.14.11
- Visual Studio Code
- Git
- Python virtual environment (`.venv`)

Analytical Approach:

The project followed a structured data analytics workflow involving:

- Data generation, inspection and preprocessing.
- Exploratory Data Analysis (EDA).
- Pearson correlation and statistical significance testing.
- Simple and Multiple Linear Regression.
- Model evaluation and residual diagnostics.
- Data visualisation and interpretation of findings.

For detailed methodology, results and interpretations, see (notebooks/project_report.md).

Key Findings:

The analysis produced the following key findings:

- Study hours: Strongest positive correlation with final examination scores (r = 0.7986).
- Assignment average: Moderate positive correlation (r = 0.43).
- Attendance: Positive correlation (r = 0.34).
- Sleep hours: Very weak correlation (r = 0.05).
- Social media hours: Weak negative correlation (r = -0.14).

Regression Model Comparison:

Metric      Simple Linear Regression        Multiple Linear Regression
MAE         4.2500                          0.4611 
RMSE        5.3034                          1.6038 
R-squared   0.6378                          0.9669 

Multiple Linear Regression achieved better results across all three metrics on the training dataset. Further testing on unseen data is required to assess generalisation.

Visualisations"

Study Hours vs Exam Performance
[Study Hours vs Exam Performance](outputs/figures/study_hours_vs_exam_score.png)

Correlation Heatmap
[Correlation Heatmap](outputs/figures/correlation_heatmap.png)

Model Performance Comparison
[Model Performance Comparison](outputs/figures/model_performance_comparison.png)

Actual vs Predicted Exam Scores
[Actual vs Predicted Exam Scores](outputs/figures/actual_vs_predicted.png)

Limitations1;

- The dataset is synthetic and does not represent real university student records.
- The sample contains 500 records and may not represent the wider student population.
- Model evaluation was performed on training data, performance on unseen data remains untested.
- Influential observations were identified during regression diagnostics.

These limitations should be considered when interpreting the findings.

How to Run the Project:

Prerequisites:

- Python 3.14 or compatible version.
- Git.
- Visual Studio Code.

Setup:

1. Clone the repository:

   `
   git clone https://github.com/tshepangmakhobela/student-performance-analytics.git
   `

2. Navigate into the project directory:

   `
   cd student-performance-analytics
   `

3. Create a virtual environment:

   `
   python -m venv .venv
   `

4. Activate the virtual environment on Windows PowerShell:

   `
   .\.venv\Scripts\Activate.ps1
   `

5. Install the project dependencies:

   `
   pip install -r requirements.txt
   `

6. Run the Python scripts from the project root directory.

   Begin with the data-processing workflow:

   
   - `python src/generate_data.py`
   - `python src/introduce_data_issues.py`
   - `python src/inspect_data.py`
   - `python src/clean_data.py`
   - `python src/validate_data.py`
   

   Once data preparation is complete, run the exploratory analysis, statistical analysis, modelling, and visualisation scripts.

Project Documentation:

For a detailed explanation of the analysis, statistical results, model evaluation and conclusions, refer to:

- [Full Project Report](notebooks/project_report.md)
- [EDA Findings](notebooks/eda_findings.md)

Author

ICT Student, Aspiring Data Analyst.

This project was developed as part of my journey in building practical data analytics skills and developing an ICT portfolio.
