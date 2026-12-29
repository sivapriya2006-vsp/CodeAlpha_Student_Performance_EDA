import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 55)
print(" STUDENT ACADEMIC PERFORMANCE ANALYSIS ")
print("=" * 55)


data = {
    "Student_ID": range(1, 21),

    "Study_Hours": [
        2, 3, 4, 5, 6, 2, 7, 8, 4, 5,
        6, 3, 9, 7, 5, 8, 4, 6, 9, 3
    ],

    "Attendance": [
        65, 70, 75, 80, 85, 60, 90, 95, 72, 78,
        88, 68, 96, 92, 82, 94, 74, 86, 98, 66
    ],

    "Math_Marks": [
        45, 50, 60, 65, 75, 40, 85, 90, 55, 62,
        78, 48, 95, 88, 70, 92, 58, 76, 98, 42
    ],

    "Science_Marks": [
        48, 55, 62, 68, 78, 42, 88, 92, 58, 65,
        80, 50, 96, 90, 72, 94, 60, 79, 99, 45
    ]
}

df = pd.DataFrame(data)


df["Total_Marks"] = (
    df["Math_Marks"] + df["Science_Marks"]
)

df["Average_Marks"] = df["Total_Marks"] / 2



print("\n1. DATASET PREVIEW")
print(df.head(10))
print("\n2. DATASET INFORMATION")
print("Total Students:", len(df))
print("Total Columns:", len(df.columns))
print(df.info())

print("\n3. STATISTICAL ANALYSIS")
print(df.describe())

print("\n4. MISSING VALUES")
print(df.isnull().sum())

print("\n5. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

print("\n6. TOP PERFORMING STUDENT")

top_student = df.loc[df["Total_Marks"].idxmax()]

print(top_student)

print("\n7. SUBJECT PERFORMANCE")

print("Average Maths Marks:",
      df["Math_Marks"].mean())

print("Average Science Marks:",
      df["Science_Marks"].mean())

print("\n8. ATTENDANCE ANALYSIS")

print("Average Attendance:",
      df["Attendance"].mean())

Q1 = df["Average_Marks"].quantile(0.25)
Q3 = df["Average_Marks"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["Average_Marks"] < lower) |
    (df["Average_Marks"] > upper)
]

print("\n9. OUTLIER ANALYSIS")
print("Number of outliers:", len(outliers))

sns.set_theme(style="whitegrid")

plt.figure(figsize=(9, 5))

plt.bar(
    df["Student_ID"],
    df["Average_Marks"]
)

plt.title("Student Academic Performance")
plt.xlabel("Student ID")
plt.ylabel("Average Marks")

plt.tight_layout()
plt.savefig("student_marks.png")
plt.show()

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Average_Marks"
)

plt.title("Study Hours vs Average Marks")

plt.tight_layout()
plt.savefig("study_hours_analysis.png")
plt.show()

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Attendance",
    bins=8,
    kde=True
)

plt.title("Student Attendance Distribution")

plt.tight_layout()
plt.savefig("attendance_analysis.png")
plt.show()

subject_data = pd.DataFrame({
    "Subject": ["Maths", "Science"],
    "Average Marks": [
        df["Math_Marks"].mean(),
        df["Science_Marks"].mean()
    ]
})

plt.figure(figsize=(7, 5))

sns.barplot(
    data=subject_data,
    x="Subject",
    y="Average Marks"
)

plt.title("Subject-wise Average Performance")

plt.tight_layout()
plt.savefig("subject_comparison.png")
plt.show()

# Step 13: Correlation analysis

print("\n10. CORRELATION ANALYSIS")

print(
    df[[
        "Study_Hours",
        "Attendance",
        "Average_Marks"
    ]].corr()
)

df.to_csv(
    "Student_Performance_Dataset.csv",
    index=False
)

print("\nDataset saved successfully!")

print("\n" + "=" * 55)
print(" EDA ANALYSIS COMPLETED SUCCESSFULLY ")
print("=" * 55)