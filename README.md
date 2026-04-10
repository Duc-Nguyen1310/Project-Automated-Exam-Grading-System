# Project: Automated Exam Grading System

## 1. Project Description
This Python-based utility is designed to automate the process of grading multiple-choice exams from raw text files. It processes student responses, validates data integrity, calculates scores based on a specific marking scheme, and generates comprehensive statistical reports.

## 2. Features
- **Data Validation:** Detects invalid data rows (incorrect number of values or invalid Student ID formats).
- **Automated Grading:** Scores 25 questions per student:
    - **+4 points** for a correct answer.
    - **0 points** for a blank answer.
    - **-1 point** for an incorrect answer.
    - **Total possible score:** 100.
- **Statistical Analysis:** Calculates Mean, Median, Highest/Lowest scores, and Score Range.
- **Error Tracking:** Identifies the questions most frequently skipped or answered incorrectly by the class.
- **Result Export:** Automatically generates a `[filename]_grades.txt` file containing student IDs and their respective scores.

## 3. Technologies Used
- **Language:** Python 3.x
- **Libraries:** - `pandas`: For high-performance data manipulation and statistical analysis.
    - `numpy`: For efficient vectorized calculations.
    - `re`: For regex-based data validation.

## 4. Installation & Requirements
Ensure you have Python 3 installed. You will need to install the required libraries via pip:

```bash
pip install pandas numpy