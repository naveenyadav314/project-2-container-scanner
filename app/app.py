from flask import Flask, render_template, jsonify
import sqlite3
import json
from db import get_latest_report, get_all_reports

app = Flask(__name__)

@app.route("/")
def dashboard():
    report = get_latest_report()

    if not report:
        return render_template("index.html", error="No scan report available.")

    results = report.get("Results", [])
    vulns = []

    for r in results:
        for v in r.get("Vulnerabilities", []):
            vulns.append(v)

    severity_count = {}
    for v in vulns:
        sev = v.get("Severity", "UNKNOWN").upper()
        severity_count[sev] = severity_count.get(sev, 0) + 1

    return render_template("index.html",
                           vulns=vulns,
                           severity_count=severity_count)

@app.route("/reports")
def all_reports():
    return jsonify(get_all_reports())

@app.route("/api/v1/vulnerabilities")
def api_vulnerabilities():
    return jsonify(get_latest_report())

if __name__ == "__main__":
    app.run(debug=True, port=5000)
