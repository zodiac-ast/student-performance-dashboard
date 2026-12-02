# 📊 Student Performance Dashboard

An interactive dashboard for analyzing student academic performance using Python, NumPy, Pandas, Matplotlib, and Streamlit.

## 🚀 Live Demo

[**Open Student Performance Dashboard**](https://zodiac-ast-student-performance-dashboard-app-2oaqjd.streamlit.app/)

## 📌 Project Overview

The Student Performance Dashboard is a data analysis project designed to explore the relationship between students' study habits, attendance, previous scores, and exam performance.

It uses Python data analysis libraries and Streamlit to create an interactive dashboard where users can filter student records, explore statistics, and visualize academic performance.

## 🎯 Project Objectives

- Analyze student academic performance.
- Explore the relationship between study hours and exam scores.
- Investigate attendance and academic performance.
- Calculate score improvements.
- Categorize students based on exam scores.
- Build an interactive dashboard using Streamlit.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **NumPy** – Numerical operations and feature engineering.
- **Pandas** – Data manipulation and analysis.
- **Matplotlib** – Data visualization.
- **Streamlit** – Interactive dashboard development.

## 📂 Project Structure

```text
Student_Performance_Project/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── students.csv
│
├── main.py
├── app.py
├── README.md
└── requirements.txt
```

## 📊 Dataset Description

The dataset contains 15 student records with the following columns:

| Column | Description |
|---|---|
| Student_ID | Unique student identifier |
| Study_Hours | Hours spent studying |
| Attendance | Attendance percentage |
| Previous_Score | Previous academic score |
| Exam_Score | Current examination score |

### Feature Engineering

Two additional columns were created:

- **Score_Improvement:** Difference between current exam score and previous score.
- **Performance:** Categorizes students into:
  - Excellent (80 and above)
  - Good (60–79)
  - Needs Improvement (below 60)

## 📈 Data Analysis

The project includes:

- Dataset exploration and statistical summaries.
- Missing-value and duplicate checks.
- Data filtering and sorting.
- Grouping and aggregation.
- Feature engineering.
- Performance categorization.
- Correlation exploration.

## 📊 Visualizations

The dashboard includes four interactive visualizations:

1. **Bar Chart:** Average exam score by study hours.
2. **Scatter Plot:** Relationship between study hours and exam scores.
3. **Histogram:** Distribution of exam scores.
4. **Pie Chart:** Distribution of student performance categories.

## 🎛️ Interactive Dashboard Features

- Dynamic KPI cards.
- Filter students by study hours.
- Filter students by performance category.
- Display filtered student records.
- Calculate statistics based on selected filters.
- Interactive charts that update automatically.
- Empty-result handling.
- Custom cool-blue dashboard theme.

## 🔍 Key Findings

Based on the 15-student sample dataset:

- Students who study more hours generally tend to achieve higher exam scores.
- Higher attendance appears to be associated with better exam performance.
- 7 out of 15 students improved their scores compared with their previous scores.
- Student performance is distributed across three categories: Excellent, Good, and Needs Improvement.

**Note:** These observations describe patterns in this small dataset. They do not establish causation or necessarily represent a larger student population.

## 💻 Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/student-performance-dashboard.git
```

### 2. Navigate to the project directory

```bash
cd student-performance-dashboard
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

## ⚠️ Limitations

- The dataset contains only 15 student records.
- The findings may not generalize to larger student populations.
- Correlation does not necessarily imply causation.
- More data and additional features would be needed for deeper analysis.

## 🔮 Future Improvements

- Use a larger real-world student dataset.
- Add more advanced statistical analysis.
- Explore machine learning models for predicting student performance.
- Add more interactive visualizations.
- Include additional student-related features.

## 👨‍💻 Author

**Zodiac-AST**

GitHub: [zodiac-ast](https://github.com/zodiac-ast)

---

⭐ If you find this project interesting, feel free to explore the repository and try the live dashboard!