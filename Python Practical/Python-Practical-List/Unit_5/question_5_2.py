"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 5
Question Number: 5.2
"""

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aman", "Riya", "Karan", "Neha", "Pooja", "Rahul", "Simran", "Arjun",
             "Meena", "Dev", "Isha", "Vikas", "Tina", "Mohit", "Anu", "Rohit",
             "Kavya", "Nikhil", "Sana", "Varun"],
    "Python": [85, 78, 92, 45, 67, 56, 88, 73, 95, 39, 81, 62, 76, 54, 90, 69, 83, 48, 72, 87],
    "Maths": [80, 74, 89, 50, 65, 60, 91, 70, 93, 42, 78, 66, 72, 58, 88, 71, 85, 46, 75, 82],
    "DBMS": [88, 82, 94, 48, 70, 64, 86, 76, 90, 35, 84, 68, 79, 57, 92, 73, 87, 44, 77, 89],
    "OS": [76, 80, 91, 40, 62, 58, 89, 72, 96, 38, 79, 65, 74, 52, 85, 67, 82, 43, 70, 88],
    "English": [90, 85, 88, 55, 72, 66, 92, 78, 94, 45, 86, 70, 80, 60, 91, 75, 89, 50, 81, 87]
}

df = pd.DataFrame(data)
subjects = ["Python", "Maths", "DBMS", "OS", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
print("--- Student Data ---")
print(df)
print("\nSubject averages:")
print(averages)
print("\nGrade counts:")
print(df["Grade"].value_counts())

# Chart 1: Average marks in each subject
plt.figure(figsize=(8, 5))
averages.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
for i, value in enumerate(averages):
    plt.text(i, value + 1, str(round(value, 1)), ha="center")
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

# Chart 2: Grade distribution
grade_counts = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(7, 5))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.08 if value == grade_counts.max() else 0 for value in grade_counts],
        startangle=90)
plt.title("Grade Distribution")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# Chart 3: Percentage distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black")
plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved subject_averages.png, grade_distribution.png and percentage_histogram.png")
