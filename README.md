# Student Performance Analysis

## Project Overview

This project explores student academic performance using Python, NumPy, Pandas, and Matplotlib.

The goal is to analyze how study hours and attendance relate to students' exam scores, identify performance patterns, and visualize the results.

## Dataset Description

The dataset contains 15 student records and the following columns:

| Column | Description |
|---|---|
| Student_ID | Unique student identifier |
| Study_Hours | Hours spent studying |
| Attendance | Attendance percentage |
| Previous_Score | Previous academic score |
| Exam_Score | Current exam score |

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Streamlit (interactive dashboard)

## Analysis Performed

- Dataset exploration and statistical summaries
- Missing-value and duplicate checks
- Data filtering and sorting
- Grouping and aggregation
- Score improvement calculation
- Student performance categorization
- Performance distribution analysis

## Visualizations

The project includes:

1. Bar chart: Average exam scores by study hours.
2. Scatter plot: Study hours versus exam scores.
3. Histogram: Distribution of exam scores.
4. Pie chart: Student performance distribution.

## Key Findings

- Study hours generally show a positive relationship with exam scores.
- Higher attendance generally appears alongside higher exam scores.
- 7 out of 15 students improved their scores compared with their previous scores.
- Students are evenly distributed across the three performance categories.

## Project Structure

```text
Student_Performance_Project/
│
├── data/
│   └── students.csv
│
├── main.py
├── README.md
└── requirements.txt
```

## How to Run Locally

1. Clone this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the analysis:

```bash
python main.py
```

## Limitations

This project uses a small dataset of 15 students. Its findings are useful for practicing data analysis but should not be generalized to all students or interpreted as proof of causation.

## Future Improvements

- Build an interactive Streamlit dashboard.
- Add interactive filters and visualizations.
- Explore larger student-performance datasets.

## Author

Created as a practical Python data-analysis project.