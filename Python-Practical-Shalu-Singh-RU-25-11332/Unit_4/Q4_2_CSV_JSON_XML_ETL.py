# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
from statistics import mean

INPUT_CSV = Path("students.csv")
OUTPUT_JSON = Path("cleaned_students.json")
OUTPUT_XML = Path("cleaned_students.xml")
OUTPUT_HTML = Path("student_report.html")
THRESHOLD = 70

sample_records = [
    {"ID": 101, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 102, "Name": "Diya", "Branch": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": 103, "Name": "Kabir", "Branch": "CSE", "Score": 65, "Status": "Pass"},
    {"ID": 104, "Name": "Meera", "Branch": "IT", "Score": 92, "Status": "Pass"},
    {"ID": 105, "Name": "Ishaan", "Branch": "ECE", "Score": 58, "Status": "Pass"},
    {"ID": 106, "Name": "Anaya", "Branch": "IT", "Score": 81, "Status": "Pass"},
    {"ID": 107, "Name": "Reyansh", "Branch": "CSE", "Score": 73, "Status": "Pass"},
    {"ID": 108, "Name": "Sara", "Branch": "ECE", "Score": 69, "Status": "Pass"},
    {"ID": 109, "Name": "Vivaan", "Branch": "IT", "Score": 95, "Status": "Pass"},
    {"ID": 110, "Name": "Myra", "Branch": "CSE", "Score": 84, "Status": "Pass"},
]

# Create a sample CSV input file
with INPUT_CSV.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["ID", "Name", "Branch", "Score", "Status"])
    writer.writeheader()
    writer.writerows(sample_records)

# Read CSV and clean records
with INPUT_CSV.open("r", newline="", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

for row in records:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in records]
group_summary = {}
for branch in sorted({row["Branch"] for row in records}):
    group_scores = [row["Score"] for row in records if row["Branch"] == branch]
    group_summary[branch] = {
        "count": len(group_scores),
        "mean": round(mean(group_scores), 2),
        "min": min(group_scores),
        "max": max(group_scores),
    }

filtered = [row for row in records if row["Score"] >= THRESHOLD]

with OUTPUT_JSON.open("w", encoding="utf-8") as file:
    json.dump({"summary_by_branch": group_summary,
               "threshold": THRESHOLD,
               "records": filtered}, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(OUTPUT_XML, encoding="utf-8", xml_declaration=True)

html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in filtered
)
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Student Performance Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; }}
h1 {{ color: #203864; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #bbb; padding: 9px; text-align: left; }}
th {{ background: #d9eaf7; }}
tr:nth-child(even) {{ background: #f4f7fb; }}
</style>
</head>
<body>
<h1>Student Performance Report</h1>
<p>Threshold: score greater than or equal to {THRESHOLD}</p>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{html_rows}
</table>
</body>
</html>"""
OUTPUT_HTML.write_text(html, encoding="utf-8")

print("Total records:", len(records))
print("Overall mean score:", round(mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))
print("\nBranch-wise summary:")
for branch, values in group_summary.items():
    print(branch, values)
print(f"\nRecords with score >= {THRESHOLD}: {len(filtered)}")
print("Created:", OUTPUT_JSON, OUTPUT_XML, OUTPUT_HTML)
