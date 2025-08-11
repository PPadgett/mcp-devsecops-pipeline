#!/usr/bin/env python3
"""
Alternative DAST script that doesn't require Docker.
Uses Python-based tools to perform basic security scanning.
"""

import json
import subprocess
import sys
import urllib.request
import urllib.error
from pathlib import Path
from typing import Dict, Any


def check_url_accessibility(url: str) -> Dict[str, Any]:
    """Check if a URL is accessible and return basic security headers."""
    result = {
        "url": url,
        "accessible": False,
        "status_code": None,
        "headers": {},
        "security_headers": {},
        "errors": [],
    }

    try:
        req = urllib.request.Request(url)
        req.add_header("User-Agent", "MCP-DAST-Scanner/1.0")

        with urllib.request.urlopen(req, timeout=10) as response:
            result["accessible"] = True
            result["status_code"] = response.status
            result["headers"] = dict(response.headers)

            # Check for security headers
            security_headers = [
                "X-Content-Type-Options",
                "X-Frame-Options",
                "X-XSS-Protection",
                "Strict-Transport-Security",
                "Content-Security-Policy",
                "Referrer-Policy",
            ]

            for header in security_headers:
                if header in response.headers:
                    result["security_headers"][header] = response.headers[header]
                else:
                    result["security_headers"][header] = "MISSING"

    except urllib.error.HTTPError as e:
        result["status_code"] = e.code
        result["errors"].append(f"HTTP Error: {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        result["errors"].append(f"URL Error: {e.reason}")
    except Exception as e:
        result["errors"].append(f"Unexpected error: {str(e)}")

    return result


def scan_with_bandit() -> Dict[str, Any]:
    """Run Bandit security scanner on Python files."""
    print("Running Bandit security scanner...")

    result = {"tool": "bandit", "findings": [], "summary": {}}

    try:
        # Run bandit on Python files
        cmd = ["bandit", "-r", ".", "-f", "json", "--exclude", "tests/,venv/,env/"]
        process = subprocess.run(cmd, capture_output=True, text=True, timeout=60)

        if process.returncode == 0:
            try:
                bandit_output = json.loads(process.stdout)
                result["findings"] = bandit_output.get("results", [])
                result["summary"] = bandit_output.get("metrics", {})
            except json.JSONDecodeError:
                result["errors"] = ["Failed to parse Bandit JSON output"]
        else:
            result["errors"] = [f"Bandit failed with return code {process.returncode}"]

    except subprocess.TimeoutExpired:
        result["errors"] = ["Bandit scan timed out"]
    except Exception as e:
        result["errors"] = [f"Bandit scan failed: {str(e)}"]

    return result


def scan_with_safety() -> Dict[str, Any]:
    """Run Safety security scanner on dependencies."""
    print("Running Safety security scanner...")

    result = {"tool": "safety", "findings": [], "summary": {}}

    try:
        # Run safety check
        cmd = ["safety", "check", "--json"]
        process = subprocess.run(cmd, capture_output=True, text=True, timeout=60)

        if process.returncode == 0:
            try:
                safety_output = json.loads(process.stdout)
                result["findings"] = safety_output
                result["summary"]["total_findings"] = len(safety_output)
            except json.JSONDecodeError:
                result["errors"] = ["Failed to parse Safety JSON output"]
        else:
            result["errors"] = [f"Safety failed with return code {process.returncode}"]

    except subprocess.TimeoutExpired:
        result["errors"] = ["Safety scan timed out"]
    except Exception as e:
        result["errors"] = [f"Safety scan failed: {str(e)}"]

    return result


def main():
    """Main function to run DAST scans."""
    output_file = Path("dast-alternative.json")

    # Get MCP_BASE_URL from environment
    mcp_base_url = sys.environ.get("MCP_BASE_URL", "http://localhost:8000")

    print(f"Running DAST scan for: {mcp_base_url}")

    # Initialize results
    dast_results = {
        "scan_type": "alternative_dast",
        "target_url": mcp_base_url,
        "scans": {},
    }

    # 1. Check URL accessibility and security headers
    print("Checking URL accessibility and security headers...")
    dast_results["scans"]["url_check"] = check_url_accessibility(mcp_base_url)

    # 2. Run Bandit security scanner
    dast_results["scans"]["bandit"] = scan_with_bandit()

    # 3. Run Safety security scanner
    dast_results["scans"]["safety"] = scan_with_safety()

    # Write results to file
    with open(output_file, "w") as f:
        json.dump(dast_results, f, indent=2)

    print(f"DAST scan completed: {output_file}")

    # Print summary
    print("\n=== DAST Scan Summary ===")

    url_check = dast_results["scans"]["url_check"]
    if url_check["accessible"]:
        print(f"✅ URL accessible (Status: {url_check['status_code']})")
        missing_headers = [
            h for h, v in url_check["security_headers"].items() if v == "MISSING"
        ]
        if missing_headers:
            print(f"⚠️  Missing security headers: {', '.join(missing_headers)}")
        else:
            print("✅ All security headers present")
    else:
        print(f"❌ URL not accessible: {', '.join(url_check['errors'])}")

    bandit = dast_results["scans"]["bandit"]
    if "errors" not in bandit:
        print(f"✅ Bandit scan completed ({len(bandit['findings'])} findings)")
    else:
        print(f"❌ Bandit scan failed: {', '.join(bandit['errors'])}")

    safety = dast_results["scans"]["safety"]
    if "errors" not in safety:
        print(
            f"✅ Safety scan completed ({safety['summary']['total_findings']} findings)"
        )
    else:
        print(f"❌ Safety scan failed: {', '.join(safety['errors'])}")


if __name__ == "__main__":
    main()
