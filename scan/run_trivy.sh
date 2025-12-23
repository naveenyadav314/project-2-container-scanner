#!/usr/bin/env bash
set -e

IMAGE=$1
OUTPUT_DIR="scan_output"

mkdir -p $OUTPUT_DIR

echo "[*] Running Trivy scan..."
trivy image --format json --output $OUTPUT_DIR/report.json $IMAGE

echo "[*] Converting report to Markdown + DB entry..."
python scan/trivy_to_md.py $OUTPUT_DIR/report.json $OUTPUT_DIR/report.md
