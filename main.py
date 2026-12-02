
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Student information
data = {
    "Student_ID": np.arange(1, 16),

    "Study_Hours": [
        2, 3, 5, 4, 6,
        8, 1, 7, 3, 9,
        5, 6, 2, 8, 4
    ],

    "Attendance": [
        65, 70, 85, 80, 90,
        95, 50, 92, 75, 98,
        82, 88, 60, 96, 78
    ],

    "Previous_Score": [
        50, 55, 70, 65, 75,
        85, 40, 80, 60, 90,
        72, 78, 45, 88, 68
    ],

    "Exam_Score": [
        48, 52, 72, 63, 78,
        88, 35, 82, 58, 94,
        70, 80, 42, 91, 66
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save dataset
df.to_csv("data/students.csv", index=False)

# print(df)



# 1. Display first 5 rows
# print("\nFirst 5 Students:")
# print(df.head())

# 2. Display dataset information
# print("\nDataset Information:")
# df.info()

# 3. Display statistical summary
# print("\nStatistical Summary:")
# print(df.describe())

# 4. Check dataset dimensions
# print("\nDataset Shape:")
# print(df.shape)

# 5. Check missing values
# print("\nMissing Values:")
# print(df.isnull().sum())



# Check duplicate rows
# print("Duplicate rows:")
# print(df.duplicated().sum())

# Check missing values
# print("\nMissing values:")
# print(df.isnull().sum())

# Check unique values
# print("\nUnique values:")
# print(df.nunique())

# Check data types
# print("\nData types:")
# print(df.dtypes)




# Students who scored above 80
# high_scores = df[df["Exam_Score"] > 80]

# print("Students scoring above 80:")
# print(high_scores)

# Students who studied more than 5 hours
# hardworking_students = df[df["Study_Hours"] > 5]

# print("\nStudents studying more than 5 hours:")
# print(hardworking_students)

# Students with attendance above 80%
# good_attendance = df[df["Attendance"] > 80]

# print("\nStudents with attendance above 80:")
# print(good_attendance)


# good_previous_score = df[df["Previous_Score"] > 70]
# print(good_previous_score)

# clever_students = df[(df["Study_Hours"] >=5) & (df["Exam_Score"] > 70)]
# print(clever_students)

# lowest_exam_scorer = df.sort_values(by="Exam_Score", ascending=True)
# print(lowest_exam_scorer.head(3))

# top_attended = df.sort_values(by="Attendance", ascending=False)
# print(top_attended)
# average_scores = df.groupby("Study_Hours")["Attendance"].mean()
# print(average_scores)

# max_scores = df.groupby("Study_Hours")["Exam_Score"].max()
# print(max_scores)

# averages= df[["Previous_Score", "Exam_Score"]].mean()
# print(averages)



# df["Score_Improvement"] = (
#     df["Exam_Score"] - df["Previous_Score"]
# )
# print(df)

conditions = df["Exam_Score"] >=80, df["Exam_Score"]>=60  ## to count how many students belong to each performance category we need to keep this 3 lines of code.
choices = ("Excellent", "Good")
df["Performance"] = np.select(conditions, choices, default="Needs Improvement")    
# print(df[["Exam_Score", "Performance"]])

# this is another way 
# df["Performance"] = np.where(
#     df["Exam_Score"] >= 80,
#     "Excellent",
#     np.where(df["Exam_Score"] >= 60, "Good", "Needs Improvement"),
# )

# Add the new Performance column to df
df["Performance"] = np.select(conditions, choices, default="Needs Improvement")

# Overwrite the exact original file inside your data folder
df.to_csv("data/students.csv", index=False)

# df_check = pd.read_csv("data/students.csv")
# print(df_check.head())

performance_counts = df["Performance"].value_counts()
# print(performance_counts)

performance_percentage = df["Performance"].value_counts(normalize=True) * 100

# print(performance_percentage)




## matplot

average_exam_scores = df.groupby("Study_Hours")["Exam_Score"].mean()

# plt.figure(figsize=(8, 5))
# plt.bar(
#     average_exam_scores.index,
#     average_exam_scores.values
# )

# plt.xlabel("Study Hours")
# plt.ylabel("Average Exam Score")
# plt.title("Average Exam Score by Study Hours")

# plt.show()

# Updated version
# plt.figure(figsize=(8, 5))
# plt.bar(
#     average_exam_scores.index,
#     average_exam_scores.values,
#     color="skyblue",
#     edgecolor="black"
# )
# plt.xlabel("Study Hours")
# plt.ylabel("Average Exam Score")
# plt.title("Average Exam Score by Study Hours")

# plt.grid(axis="y", linestyle="--", alpha=0.5)
# plt.show()


# plt.figure(figsize=(8, 5))
# plt.scatter(
#     df["Study_Hours"],
#     df["Exam_Score"],
#     color="green",
#     marker="o"
# )
# plt.xlabel("Study Hours")
# plt.ylabel("Exam Score")
# plt.title("Study Hours vs Exam Score")

# plt.grid(True, linestyle="--", alpha=0.5)
# plt.show()

# plt.figure(figsize=(8, 5))

# plt.hist(
#     df["Exam_Score"],
#     bins=5,
#     color="orange",
#     edgecolor="black"
# )
# plt.xlabel("Exam Score")
# plt.ylabel("Number of Students")
# plt.title("Distribution of Exam Scores")

# plt.grid(axis="y", linestyle="--", alpha=0.5)
# plt.show()


performance_counts = df["Performance"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    performance_counts,
    labels=performance_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Performance Distribution")

plt.show()