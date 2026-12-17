# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

sample_logs = [
    "2026-12-17 09:00:00 INFO Server started successfully",
    "2026-12-17 09:01:00 INFO User login completed",
    "2026-12-17 09:02:00 WARNING Disk space is getting low",
    "2026-12-17 09:03:00 ERROR Database connection failed",
    "2026-12-17 09:04:00 INFO Database connection restored",
    "2026-12-17 09:05:00 INFO User requested dashboard",
    "2026-12-17 09:06:00 WARNING High memory usage detected",
    "2026-12-17 09:07:00 INFO Dashboard loaded successfully",
    "2026-12-17 09:08:00 ERROR Payment service timeout",
    "2026-12-17 09:09:00 INFO Payment retry started",
    "2026-12-17 09:10:00 INFO Payment completed",
    "2026-12-17 09:11:00 WARNING Slow response from service",
    "2026-12-17 09:12:00 INFO Backup started",
    "2026-12-17 09:13:00 INFO Backup completed",
    "2026-12-17 09:14:00 ERROR File permission denied",
    "2026-12-17 09:15:00 INFO Administrator notified",
    "2026-12-17 09:16:00 WARNING CPU usage is high",
    "2026-12-17 09:17:00 INFO Monitoring is active",
    "2026-12-17 09:18:00 ERROR Network request failed",
    "2026-12-17 09:19:00 INFO Server health check passed",
]

# Write mode: create sample log file
with open(LOG_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

# Read mode: analyze the log file
with open(LOG_FILE, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1
    word_counter.update(word.lower() for word in line.split())

total_words = sum(len(line.split()) for line in lines)
total_characters = sum(len(line) for line in lines)
top_words = word_counter.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    "",
    "Severity counts:",
]
report.extend(f"{level}: {count}" for level, count in severity.items())
report.append("")
report.append("Top 5 frequent words:")
report.extend(f"{word}: {count}" for word, count in top_words)

with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

# Append mode: record each execution
with open(AUDIT_FILE, "a", encoding="utf-8") as file:
    file.write(f"Executed at: {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print(f"\nFiles created: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE}")
