# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
THRESHOLD = 60

ROWS = [
    (1, "Aarav",  "CSE",   82, "Pass"),
    (2, "Diya",   "ECE",   74, "Pass"),
    (3, "Kabir",  "CSE",   45, "Fail"),
    (4, "Meera",  "MECH",  91, "Pass"),
    (5, "Rohan",  "ECE",   58, "Fail"),
    (6, "Isha",   "CIVIL", 67, "Pass"),
    (7, "Vivaan", "MECH",  39, "Fail"),
    (8, "Anaya",  "CSE",   88, "Pass"),
    (9, "Arjun",  "CIVIL", 72, "Pass"),
    (10, "Sneha", "ECE",   63, "Pass"),
    (11, "Yash",  "CSE",   55, "Fail"),
    (12, "Tara",  "MECH",  79, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(ROWS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        records = list(csv.DictReader(f))
    for r in records:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return records


def summary(records):
    scores = [r["Score"] for r in records]
    groups = defaultdict(list)
    for r in records:
        groups[r["Branch"]].append(r["Score"])
    stats = {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count_per_branch": {b: len(v) for b, v in groups.items()},
        "mean_per_branch": {b: round(sum(v) / len(v), 2) for b, v in groups.items()},
    }
    return stats


def export_json(records, stats):
    with open("output.json", "w") as f:
        json.dump({"summary": stats, "records": records}, f, indent=4)


def export_xml(records):
    root = ET.Element("students")
    for r in records:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    ET.indent(root)
    ET.ElementTree(root).write("output.xml", encoding="utf-8", xml_declaration=True)


def export_html(records, stats):
    rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>\n" for r in records)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body {{ font-family: Arial, sans-serif; margin: 30px; }}
 table {{ border-collapse: collapse; width: 70%; }}
 th, td {{ border: 1px solid #999; padding: 8px; text-align: center; }}
 th {{ background: #2c5282; color: white; }}
 tr:nth-child(even) {{ background: #f2f2f2; }}
</style></head><body>
<h2>Students scoring >= {THRESHOLD}</h2>
<p>Overall mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']} | Count: {stats['count']}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}</table></body></html>"""
    with open("report.html", "w") as f:
        f.write(html)


def main():
    create_csv()
    records = read_csv()
    stats = summary(records)
    print("Summary statistics:")
    print(json.dumps(stats, indent=2))

    filtered = [r for r in records if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(records)} records have Score >= {THRESHOLD}")

    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, summary(filtered))
    print("Created: students.csv, output.json, output.xml, report.html")


if __name__ == "__main__":
    main()
