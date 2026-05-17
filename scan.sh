#!/bin/bash
# DevSecOps Security Scanner
# Scans Docker images for vulnerabilities using Trivy

IMAGE=${1:-"devops-portfolio-flask-app:latest"}
REPORT_FILE="security-report-$(date +%Y%m%d-%H%M%S).txt"

echo "============================================"
echo "   DEVSECOPS SECURITY SCANNER"
echo "   $(date)"
echo "============================================"
echo ""
echo "🔍 Scanning image: $IMAGE"
echo ""

# Scan for vulnerabilities
echo "📊 VULNERABILITY SUMMARY:"
trivy image --severity HIGH,CRITICAL --no-progress $IMAGE 2>/dev/null | tee $REPORT_FILE

echo ""
echo "📋 FULL SCAN (ALL severities):"
trivy image --no-progress $IMAGE 2>/dev/null | tail -20

echo ""
echo "✅ Report saved to: $REPORT_FILE"
echo "============================================"
