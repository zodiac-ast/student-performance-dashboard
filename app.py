
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# 1. Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)


# 2. Dashboard title
st.title("📊 Student Performance Analytics")

st.caption(
    "An interactive dashboard for exploring student "
    "performance, study habits, and academic progress."
)

st.divider()

st.write(
    "An interactive dashboard for analyzing student "
    "performance using Python, Pandas, NumPy, and Matplotlib."
)


# 3. Load dataset
df = pd.read_csv("data/students.csv")


# 4. Feature engineering
df["Score_Improvement"] = (
    df["Exam_Score"] - df["Previous_Score"]
)

conditions = [
    df["Exam_Score"] >= 80,
    df["Exam_Score"] >= 60
]

choices = ["Excellent", "Good"]

df["Performance"] = np.select(
    conditions,
    choices,
    default="Needs Improvement"
)


# 5. Sidebar filters
st.sidebar.header("Filter Students")

min_hours = int(df["Study_Hours"].min())
max_hours = int(df["Study_Hours"].max())

selected_hours = st.sidebar.slider(
    "Select Study Hours",
    min_value=min_hours,
    max_value=max_hours,
    value=(min_hours, max_hours)
)

performance_options = [
    "Excellent",
    "Good",
    "Needs Improvement"
]

selected_performance = st.sidebar.multiselect(
    "Select Performance Category",
    options=performance_options,
    default=performance_options
)


# 6. Filter dataset
filtered_df = df[
    (df["Study_Hours"] >= selected_hours[0]) &
    (df["Study_Hours"] <= selected_hours[1]) &
    (df["Performance"].isin(selected_performance))
]

st.divider()
st.subheader("📋 Student Records")


# 7. Display filtered results
st.subheader("Filtered Student Records")

st.write(f"Showing {len(filtered_df)} students")

st.dataframe(filtered_df)


# 8. Check whether filtered data is empty
if not filtered_df.empty:

    # 9. KPI calculations
    total_students = len(filtered_df)

    average_exam_score = filtered_df["Exam_Score"].mean()

    average_attendance = filtered_df["Attendance"].mean()

    improved_students = (
        filtered_df["Score_Improvement"] > 0
    ).sum()

    # 10, KPI cards
    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="👨‍🎓 Total Students",
            value=total_students
        )

    with col2:
        st.metric(
            label="📊 Average Exam Score",
            value=f"{average_exam_score:.2f}"
        )

    with col3:
        st.metric(
            label="📅 Average Attendance",
            value=f"{average_attendance:.2f}%"
        )

    with col4:
        st.metric(
            label="📈 Students Improved",
            value=improved_students
        )

    st.divider()
    st.subheader("📌 Filtered Data Summary")

    
    # 11. Filtered data summary
    st.subheader("Filtered Data Summary")

    st.write(
        "Average Exam Score:",
        round(filtered_df["Exam_Score"].mean(), 2)
    )

    st.write(
        "Highest Exam Score:",
        filtered_df["Exam_Score"].max()
    )

    st.write(
        "Lowest Exam Score:",
        filtered_df["Exam_Score"].min()
    )

    st.write(
        "Average Study Hours:",
        round(filtered_df["Study_Hours"].mean(), 2)
    )

    
    # 12. Visualizations
    st.divider()
    st.subheader("📈 Student Performance Analysis")

    # First row: Bar chart and Scatter plot
    col1, col2 = st.columns(2)

    with col1:

        st.write("### Average Exam Score by Study Hours")

        average_scores = (
            filtered_df.groupby("Study_Hours")["Exam_Score"].mean()
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.bar(
            average_scores.index,
            average_scores.values,
            color="#168AAD",
            edgecolor="#142D4E",
            width=0.7
        )

        ax.set_xlabel("Study Hours")
        ax.set_ylabel("Average Exam Score")
        ax.set_title("Average Exam Score by Study Hours")
        ax.grid(axis="y", linestyle="--", alpha=0.4)

        st.pyplot(fig)
        plt.close(fig)


    with col2:

        st.write("### Study Hours vs Exam Scores")

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.scatter(
            filtered_df["Study_Hours"],
            filtered_df["Exam_Score"],
            color="#52B6C9",
            edgecolor="#142D4E",
            s=80
        )

        ax.set_xlabel("Study Hours")
        ax.set_ylabel("Exam Score")
        ax.set_title("Study Hours vs Exam Scores")
        ax.grid(True, linestyle="--", alpha=0.4)

        st.pyplot(fig)
        plt.close(fig)


    # Second row: Histogram and Pie chart
    col3, col4 = st.columns(2)

    with col3:

        st.write("### Exam Score Distribution")

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.hist(
            filtered_df["Exam_Score"],
            bins=5,
            color="#52B6C9",
            edgecolor="#142D4E"
        )

        ax.set_xlabel("Exam Score")
        ax.set_ylabel("Number of Students")
        ax.set_title("Distribution of Exam Scores")
        ax.grid(axis="y", linestyle="--", alpha=0.4)

        st.pyplot(fig)
        plt.close(fig)


    with col4:

        st.write("### Student Performance Distribution")

        performance_counts = (
            filtered_df["Performance"].value_counts()
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.pie(
            performance_counts,
            labels=performance_counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=["#168AAD", "#52B6C9", "#A9D6E5"],
            wedgeprops={"edgecolor": "white", "linewidth": 2}
        )

        ax.set_title("Performance Categories")

        st.pyplot(fig)
        plt.close(fig)



else:
    st.warning(
        "No students match the selected filters. "
        "Try changing your filters."
    )
