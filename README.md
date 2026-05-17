# 🔒 DevSecOps Security Scanner

Automated Docker image vulnerability scanner using Trivy.
Identifies CRITICAL and HIGH severity vulnerabilities before deployment.

## 📸 Sample Output
- Scans Docker images for CVEs
- Classifies by CRITICAL/HIGH severity
- Saves full JSON report automatically

## 🚀 Usage
```bash
# Scan any Docker image
python3 scanner.py python:3.11-slim
python3 scanner.py ubuntu:latest
python3 scanner.py nginx:latest

# Or use bash script
./scan.sh python:3.11-slim
```

## 🛠️ Tech Stack
- Trivy (vulnerability scanner)
- Python 3
- Bash scripting
- JSON reporting

## 👤 Author
Prasad Sonar — [GitHub](https://github.com/prasad-sonar-code)
