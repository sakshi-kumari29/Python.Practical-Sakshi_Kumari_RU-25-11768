"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 1
Question Number: 1.3
"""

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = []
    for j in range(4):
        mark = float(input("Marks in subject " + str(j + 1) + ": "))
        marks.append(mark)
    students.append((roll, name, tuple(marks)))

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(m >= 40 for m in marks):
        passed_all += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((name, total, percentage, grade))

print("\n--- Student Results ---")
for item in results:
    print(item)

if results:
    topper = max(results, key=lambda x: x[2])
    lowest = min(results, key=lambda x: x[2])
    print("\nClass topper:", topper[0], topper[2], "%")
    print("Lowest scorer:", lowest[0], lowest[2], "%")
    print("Subject averages:", [round(x / n, 2) for x in subject_totals])
    print("Students passing all subjects:", passed_all)
    ranked = tuple(x[0] for x in sorted(results, key=lambda x: x[2], reverse=True))
    print("Ranked names:", ranked)
