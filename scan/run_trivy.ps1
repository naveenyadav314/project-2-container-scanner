param(
    [string]$image = "vuln-app:latest"
)

Write-Host "[*] Running Trivy scan..."

# Create output directory
New-Item -ItemType Directory -Force -Path "scan_output" | Out-Null

# Full path to Trivy (your actual location)
$trivy = "$HOME\scoop\shims\trivy.exe"


# Run scan
& $trivy image --format json --output scan_output/report.json $image

Write-Host "[*] Scan completed."

Write-Host "[*] Converting report to Markdown + inserting into DB..."
python scan/trivy_to_md.py scan_output/report.json scan_output/report.md

Write-Host "✔ Scan + Report generation complete."
