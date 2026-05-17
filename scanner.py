import subprocess
import json
import datetime
import sys

def scan_image(image_name):
    print("=" * 50)
    print("   DEVSECOPS SECURITY SCANNER")
    print(f"   {datetime.datetime.now()}")
    print("=" * 50)
    print(f"\n🔍 Scanning: {image_name}\n")

    # Run trivy scan
    result = subprocess.run([
        "trivy", "image",
        "--format", "json",
        "--no-progress",
        "--severity", "HIGH,CRITICAL",
        image_name
    ], capture_output=True, text=True)

    try:
        data = json.loads(result.stdout)
        total_high = 0
        total_critical = 0

        for r in data.get("Results", []):
            vulns = r.get("Vulnerabilities", []) or []
            for v in vulns:
                if v["Severity"] == "CRITICAL":
                    total_critical += 1
                elif v["Severity"] == "HIGH":
                    total_high += 1

        print(f"🔴 CRITICAL vulnerabilities: {total_critical}")
        print(f"🟠 HIGH vulnerabilities:     {total_high}")
        print(f"📦 Total issues found:       {total_critical + total_high}")

        if total_critical == 0 and total_high == 0:
            print("\n✅ Image is SECURE — No HIGH or CRITICAL vulnerabilities!")
        elif total_critical > 0:
            print("\n❌ FAILED — Critical vulnerabilities found! Fix before deploying.")
        else:
            print("\n⚠️  WARNING — High vulnerabilities found. Review before deploying.")

        # Save report
        report_file = f"security-report-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
        with open(report_file, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"\n📋 Full report saved to: {report_file}")

    except json.JSONDecodeError:
        print("⚠️ Could not parse scan results")
        print(result.stdout)

    print("\n" + "=" * 50)

if __name__ == "__main__":
    image = sys.argv[1] if len(sys.argv) > 1 else "python:3.11-slim"
    scan_image(image)
