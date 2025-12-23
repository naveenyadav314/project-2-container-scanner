import sqlite3
import json

DB = "scan_results.db"

def get_latest_report():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT report_json FROM reports ORDER BY created_at DESC LIMIT 1")
    row = cur.fetchone()
    conn.close()

    return json.loads(row[0]) if row else None

def get_all_reports():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT id, created_at, report_json FROM reports ORDER BY created_at DESC")
    rows = cur.fetchall()
    conn.close()

    return [{"id": r[0], "created_at": r[1], "report": json.loads(r[2])} for r in rows]
