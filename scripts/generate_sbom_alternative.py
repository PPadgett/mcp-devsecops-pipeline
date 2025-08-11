#!/usr/bin/env python3
"""
Alternative SBOM generation script that doesn't require Docker.
Uses Python-based tools to generate SBOM in CycloneDX format.
"""

import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Any


def run_command(
    cmd: List[str], capture_output: bool = True
) -> subprocess.CompletedProcess:
    """Run a command and return the result."""
    try:
        result = subprocess.run(
            cmd, capture_output=capture_output, text=True, check=True
        )
        return result
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {' '.join(cmd)}")
        print(f"Error: {e}")
        sys.exit(1)


def generate_sbom_with_pip_audit() -> Dict[str, Any]:
    """Generate SBOM using pip-audit in CycloneDX format."""
    print("Generating SBOM using pip-audit...")

    # Run pip-audit to get dependency information
    result = run_command(["pip-audit", "--format", "json"])

    # Parse the output and convert to CycloneDX format
    audit_data = json.loads(result.stdout)

    # Create basic CycloneDX structure
    sbom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.4",
        "version": 1,
        "metadata": {
            "timestamp": "2024-01-01T00:00:00Z",
            "tools": [{"vendor": "Python", "name": "pip-audit", "version": "2.9.0"}],
        },
        "components": [],
    }

    # Convert pip-audit findings to components
    for finding in audit_data.get("vulnerabilities", []):
        component = {
            "type": "library",
            "name": finding.get("package", {}).get("name", "unknown"),
            "version": finding.get("package", {}).get("version", "unknown"),
            "purl": f"pkg:pypi/{finding.get('package', {}).get('name', 'unknown')}@{finding.get('package', {}).get('version', 'unknown')}",
            "vulnerabilities": [
                {
                    "id": finding.get("vulnerability", {}).get("id", "unknown"),
                    "description": finding.get("vulnerability", {}).get(
                        "description", ""
                    ),
                    "ratings": [
                        {
                            "severity": finding.get("vulnerability", {})
                            .get("severity", "unknown")
                            .upper()
                        }
                    ],
                }
            ],
        }
        sbom["components"].append(component)

    return sbom


def generate_sbom_with_requirements() -> Dict[str, Any]:
    """Generate basic SBOM from requirements.txt."""
    print("Generating basic SBOM from requirements.txt...")

    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("requirements.txt not found")
        return {}

    # Parse requirements.txt
    components = []
    with open(requirements_file, "r") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                # Parse package name and version
                if "==" in line:
                    name, version = line.split("==", 1)
                elif ">=" in line:
                    name, version = line.split(">=", 1)
                elif "<=" in line:
                    name, version = line.split("<=", 1)
                else:
                    name = line
                    version = "unknown"

                component = {
                    "type": "library",
                    "name": name.strip(),
                    "version": version.strip(),
                    "purl": f"pkg:pypi/{name.strip()}@{version.strip()}",
                }
                components.append(component)

    sbom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.4",
        "version": 1,
        "metadata": {
            "timestamp": "2024-01-01T00:00:00Z",
            "tools": [
                {"vendor": "Python", "name": "requirements-parser", "version": "1.0.0"}
            ],
        },
        "components": components,
    }

    return sbom


def main():
    """Main function to generate SBOM."""
    output_file = Path("sbom-alternative.json")

    # Try pip-audit first, fall back to requirements.txt
    try:
        sbom = generate_sbom_with_pip_audit()
        if not sbom.get("components"):
            print(
                "pip-audit didn't return components, falling back to requirements.txt"
            )
            sbom = generate_sbom_with_requirements()
    except Exception as e:
        print(f"pip-audit failed: {e}")
        print("Falling back to requirements.txt parsing")
        sbom = generate_sbom_with_requirements()

    # Write SBOM to file
    with open(output_file, "w") as f:
        json.dump(sbom, f, indent=2)

    print(f"SBOM generated successfully: {output_file}")
    print(f"Components found: {len(sbom.get('components', []))}")


if __name__ == "__main__":
    main()
