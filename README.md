Medical Data Visualizer

This project is part of the freeCodeCamp Data Analysis with Python certification.
The goal is to clean medical examination data and visualize it using categorical plots and a correlation heatmap.

Features
1. Add Overweight Column

BMI is calculated as:
BMI = weight(kg) / height(m)^2

If BMI > 25 → overweight = 1, else → 0

2. Normalize Categorical Columns

Values are normalized so that:

0 = Good
1 = Bad

Applied to: cholesterol, gluc

3. Categorical Plot

Using melted data (pd.melt) for:
cholesterol, gluc, smoke, alco, active, overweight

The plot shows counts of each category grouped by cardiovascular disease (cardio).

4. Heatmap

Before plotting:

Remove incorrect data:
ap_lo > ap_hi

Height and weight outside 2.5th–97.5th percentiles
Heatmap displays correlations between cleaned features.

Files Included
medical_data_visualizer.py — main functions (cat plot & heatmap)
main.py — runs and displays the plots
test_module.py — test file for FCC (should not be modified)
README.md — project documentation

How to Run
python main.py


This will display:

Categorical bar plot
Correlation heatmap

Tests

Run:
python test_module.py


Expected output:

..
----------------------------------------------------------------------
Ran 2 tests in X.XXXs

OK

 Technologies Used

Python
Pandas
NumPy
Seaborn
Matplotlib
