# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

students = [
    ("Aarav", 78, 82, 75, 80, 85), ("Diya", 91, 88, 94, 90, 92),
    ("Kabir", 65, 70, 68, 72, 66), ("Meera", 85, 87, 82, 89, 90),
    ("Ishaan", 55, 60, 58, 62, 57), ("Anaya", 96, 94, 98, 92, 95),
    ("Rohan", 72, 75, 70, 68, 74), ("Sara", 88, 85, 90, 87, 89),
    ("Vivaan", 42, 48, 45, 50, 46), ("Aditi", 81, 79, 84, 86, 83),
    ("Arjun", 69, 65, 72, 70, 68), ("Ira", 93, 95, 91, 94, 96),
    ("Dev", 58, 55, 62, 60, 57), ("Tara", 76, 80, 78, 74, 79),
    ("Neil", 35, 40, 38, 42, 36), ("Mira", 87, 90, 85, 88, 86),
    ("Reyansh", 63, 67, 65, 61, 69), ("Kiara", 98, 96, 95, 97, 99),
    ("Yash", 49, 52, 47, 55, 50), ("Myra", 83, 81, 88, 85, 84)
]
columns = ["Name", "Python", "Maths", "Statistics", "AI", "Communication"]
df = pd.DataFrame(students, columns=columns)
subjects = columns[1:]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def assign_grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 75:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(assign_grade)
df.to_csv("student_performance.csv", index=False)
print("Student performance:\n", df)
print("\nSubject averages:\n", df[subjects].mean())
print("\nGrade distribution:\n", df["Grade"].value_counts())

# Chart 1: subject-wise average marks with value labels.
averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# Chart 2: percentage grade distribution with the largest slice exploded.
grade_counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if count == grade_counts.max() else 0 for count in grade_counts]
plt.figure(figsize=(7, 6))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# Chart 3: overall percentage distribution.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved three high-resolution charts:")
print("subject_average_bar.png, grade_distribution_pie.png, percentage_histogram.png")
