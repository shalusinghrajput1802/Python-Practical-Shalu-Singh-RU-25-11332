# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

students = [
    ["Aarav", 85, 78, 92, 88, 81],
    ["Diya", 92, 89, 95, 91, 94],
    ["Kabir", 65, 70, 68, 72, 66],
    ["Meera", 78, 82, 80, 85, 79],
    ["Ishaan", 55, 61, 58, 63, 60],
    ["Anaya", 95, 93, 97, 96, 92],
    ["Reyansh", 72, 75, 70, 78, 74],
    ["Sara", 88, 86, 90, 84, 89],
    ["Vivaan", 45, 52, 48, 55, 50],
    ["Myra", 81, 84, 83, 80, 86],
    ["Arjun", 69, 67, 72, 70, 68],
    ["Ira", 90, 92, 88, 94, 91],
    ["Dev", 60, 64, 62, 58, 65],
    ["Kiara", 76, 79, 74, 81, 77],
    ["Rohan", 84, 80, 86, 82, 85],
    ["Tara", 98, 96, 94, 97, 99],
    ["Advik", 51, 55, 53, 50, 57],
    ["Aisha", 73, 71, 76, 74, 72],
    ["Neil", 87, 85, 83, 89, 86],
    ["Sia", 40, 46, 43, 48, 45],
    ["Om", 67, 63, 69, 65, 66],
    ["Riya", 93, 90, 92, 95, 91],
]

subjects = ["Python", "Maths", "DBMS", "English", "Statistics"]
df = pd.DataFrame(students, columns=["Student"] + subjects)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(value):
    if value >= 90:
        return "A"
    elif value >= 75:
        return "B"
    elif value >= 60:
        return "C"
    elif value >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("----- STUDENT PERFORMANCE -----")
print(df.to_string(index=False))
print("\nSubject averages:")
print(df[subjects].mean().round(2))
print("\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())

# Chart 1: Bar chart comparing subject averages
averages = df[subjects].mean()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# Chart 2: Pie chart of grade distribution
grade_counts = df["Grade"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7, 6))
largest_index = grade_counts.values.argmax()
explode = [0.10 if i == largest_index else 0 for i in range(len(grade_counts))]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grades", loc="best")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# Chart 3: Histogram of overall percentages
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved: subject_average_bar.png, grade_distribution_pie.png, "
      "percentage_histogram.png, student_performance.csv")
