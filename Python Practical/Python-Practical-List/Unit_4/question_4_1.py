"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 4
Question Number: 4.1
"""

from datetime import datetime
from collections import Counter
import re

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING Memory usage is high",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request received",
    "2026-12-01 09:25:00 INFO Request completed",
    "2026-12-01 09:30:00 WARNING Slow response detected",
    "2026-12-01 09:35:00 INFO User logout completed",
    "2026-12-01 09:40:00 ERROR File not found",
    "2026-12-01 09:45:00 INFO Backup started",
    "2026-12-01 09:50:00 INFO Backup completed",
    "2026-12-01 09:55:00 WARNING Disk space is low",
    "2026-12-01 10:00:00 INFO Server check passed",
    "2026-12-01 10:05:00 ERROR Service unavailable",
    "2026-12-01 10:10:00 INFO New user registered",
    "2026-12-01 10:15:00 INFO Email sent",
    "2026-12-01 10:20:00 WARNING Login attempt repeated",
    "2026-12-01 10:25:00 INFO Report generated",
    "2026-12-01 10:30:00 INFO Server running normally",
    "2026-12-01 10:35:00 ERROR Network timeout"
]

with open("server.log", "w") as file:
    file.write("\n".join(log_lines))

with open("server.log", "r") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1
    all_words.extend(re.findall(r"[A-Za-z]+", line.lower()))

report = []
report.append("SERVER LOG REPORT")
report.append("-----------------")
report.append("Total lines: " + str(len(lines)))
report.append("Total words: " + str(len(all_words)))
report.append("Total characters: " + str(sum(len(line) for line in lines)))
for level, count in severity.items():
    report.append(level + ": " + str(count))
report.append("Top 5 words: " + str(Counter(all_words).most_common(5)))

with open("report.txt", "w") as file:
    file.write("\n".join(report))

with open("audit.txt", "a") as file:
    file.write("Report created at " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt")
