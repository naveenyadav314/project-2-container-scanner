import json
import sys
import sqlite3
from datetime import datetime

DB = "scan_results.db"

def save_to_db(report_json):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_json TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cur.execute("INSERT INTO reports (report_json) VALUES (?)", (json.dumps(report_json),))
    conn.commit()
    conn.close()

def json_to_md(json_data, md_path):
    lines = []
    lines.append("# Trivy Vulnerability Report\n")

    sev_count = {}
    for r in json_data.get("Results", []):
        for v in r.get("Vulnerabilities", []):
            sev = v.get("Severity", "UNKNOWN")
            sev_count[sev] = sev_count.get(sev, 0) + 1

    lines.append("## Severity Summary\n")
    for k, v in sev_count.items():
        lines.append(f"- **{k}**: {v}")

    with open(md_path, "w") as f:
        f.write("\n".join(lines))

def main():
    json_file = sys.argv[1]
    md_file = sys.argv[2]

    with open(json_file, "r") as f:
        data = json.load(f)

    json_to_md(data, md_file)
    save_to_db(data)

    high = sum(v.get("Severity") in ("HIGH", "CRITICAL")
               for r in data.get("Results", [])
               for v in r.get("Vulnerabilities", []))

    if high > 0:
        print(f" Build FAILED: {high} HIGH/CRITICAL vulnerabilities found.")
        sys.exit(1)

    print("✔ No HIGH/CRITICAL vulnerabilities.")

if __name__ == "__main__":
    main()
