"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 4
Question Number: 4.2
"""

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "ECE", 72, "Pass"],
    [3, "Karan", "CSE", 91, "Pass"],
    [4, "Neha", "ME", 38, "Fail"],
    [5, "Pooja", "ECE", 66, "Pass"],
    [6, "Rahul", "CSE", 54, "Pass"],
    [7, "Simran", "ME", 79, "Pass"],
    [8, "Arjun", "ECE", 45, "Pass"],
    [9, "Meena", "CSE", 88, "Pass"],
    [10, "Dev", "ME", 31, "Fail"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

students = []
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        students.append(row)

scores = [student["Score"] for student in students]
groups = {}
for student in students:
    branch = student["Branch"]
    groups.setdefault(branch, []).append(student["Score"])

summary = {
    "count": len(scores),
    "mean": round(mean(scores), 2),
    "minimum": min(scores),
    "maximum": max(scores),
    "branch_averages": {
        branch: round(mean(values), 2) for branch, values in groups.items()
    }
}

filtered = [student for student in students if student["Score"] >= 50]
with open("students.json", "w") as file:
    json.dump({"summary": summary, "students": filtered}, file, indent=4)

root = ET.Element("Students")
for student in filtered:
    item = ET.SubElement(root, "Student")
    for key, value in student.items():
        ET.SubElement(item, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="unicode")

html = ["<html><head><title>Student Report</title></head><body>",
        "<h2>Students scoring 50 or more</h2>",
        "<table border='1' cellpadding='6'><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for student in filtered:
    html.append("<tr>" + "".join("<td>" + str(value) + "</td>" for value in student.values()) + "</tr>")
html.append("</table></body></html>")
with open("students.html", "w") as file:
    file.write("\n".join(html))

print("Summary:", summary)
print("Filtered student records:", len(filtered))
print("Created students.csv, students.json, students.xml and students.html")
