# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

log_lines = [
    "2026-12-01 08:00:00 INFO Server started successfully",
    "2026-12-01 08:05:00 INFO User login completed",
    "2026-12-01 08:10:00 WARNING Disk space is getting low",
    "2026-12-01 08:15:00 INFO Backup process started",
    "2026-12-01 08:20:00 ERROR Database connection failed",
    "2026-12-01 08:25:00 INFO Retry database connection",
    "2026-12-01 08:30:00 INFO Database connection restored",
    "2026-12-01 08:35:00 WARNING High memory usage detected",
    "2026-12-01 08:40:00 INFO User logout completed",
    "2026-12-01 08:45:00 INFO Backup process completed",
    "2026-12-01 08:50:00 ERROR File upload failed",
    "2026-12-01 08:55:00 INFO File upload retry started",
    "2026-12-01 09:00:00 INFO File upload completed",
    "2026-12-01 09:05:00 WARNING Slow response detected",
    "2026-12-01 09:10:00 INFO Health check passed",
    "2026-12-01 09:15:00 ERROR Service unavailable",
    "2026-12-01 09:20:00 INFO Service restarted",
    "2026-12-01 09:25:00 INFO Health check passed",
    "2026-12-01 09:30:00 WARNING CPU usage is high",
    "2026-12-01 09:35:00 INFO Server running normally"
]

# Write sample log using write mode.
with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
character_count = 0
for line in lines:
    character_count += len(line)
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        severity[match.group(1)] += 1
    words = re.findall(r"[A-Za-z]+", line)
    word_counter.update(word.lower() for word in words)

total_words = sum(word_counter.values())
report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {character_count}",
    f"INFO entries: {severity['INFO']}",
    f"WARNING entries: {severity['WARNING']}",
    f"ERROR entries: {severity['ERROR']}",
    "Top 5 frequent words:"
]
for word, count in word_counter.most_common(5):
    report.append(f"{word}: {count}")

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write("Analysis executed at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print("\nGenerated server.log, report.txt and updated audit.txt")
