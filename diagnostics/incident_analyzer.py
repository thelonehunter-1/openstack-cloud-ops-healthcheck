import json
import sys
from pathlib import Path
from datetime import datetime, timezone


def load_incident(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Incident file not found: {path}")

    with path.open("r", encoding="utf-8-sig") as file:
        data = json.load(file)

    if "incident" not in data:
        raise ValueError("Invalid scenario: missing incident section")

    return data["incident"]


def analyze_incident(incident):
    resources = incident.get("affected_resources", {})
    instance = resources.get("instance", {})
    compute = resources.get("compute_service", {})
    port = resources.get("network_port", {})

    findings = []
    recommendations = []

    if instance.get("status") == "ERROR":
        findings.append({
            "component": "Nova Instance",
            "resource": instance.get("name", "unknown"),
            "condition": "Instance status is ERROR",
            "severity": "CRITICAL"
        })
        recommendations.append(
            "Inspect instance fault details and Nova-related logs."
        )

    if compute.get("status") == "down":
        findings.append({
            "component": "Nova Compute",
            "resource": compute.get("host", "unknown"),
            "condition": "Compute service is DOWN",
            "severity": "CRITICAL"
        })
        recommendations.append(
            "Verify service status, heartbeat, host health, and nova-compute logs."
        )

    if port.get("status") == "DOWN" and port.get("admin_state_up"):
        findings.append({
            "component": "Neutron Port",
            "resource": port.get("id", "unknown"),
            "condition": "Port is DOWN while admin state is UP",
            "severity": "HIGH"
        })
        recommendations.append(
            "Check network agent health, binding details, and port connectivity."
        )

    if not findings:
        findings.append({
            "component": "Incident",
            "resource": incident.get("id", "unknown"),
            "condition": "No configured failure conditions detected",
            "severity": "INFO"
        })

    return {
        "incident_id": incident.get("id", "unknown"),
        "title": incident.get("title", "Untitled incident"),
        "environment": incident.get("environment", "UNKNOWN"),
        "analysis_timestamp": datetime.now(timezone.utc).isoformat(),
        "overall_status": "UNHEALTHY" if any(
            item["severity"] in ("CRITICAL", "HIGH")
            for item in findings
        ) else "HEALTHY",
        "root_cause": "UNCONFIRMED - further investigation required",
        "findings": findings,
        "recommended_actions": recommendations,
        "investigation_required": incident.get(
            "investigation_required", []
        )
    }


def print_report(report):
    print("=" * 65)
    print("       OPENSTACK CLOUD OPERATIONS INCIDENT ANALYSIS")
    print("=" * 65)
    print(f"Incident ID    : {report['incident_id']}")
    print(f"Title          : {report['title']}")
    print(f"Environment    : {report['environment']}")
    print(f"Status         : {report['overall_status']}")
    print(f"Root Cause     : {report['root_cause']}")
    print("-" * 65)

    print("DIAGNOSTIC FINDINGS")

    for number, finding in enumerate(report["findings"], start=1):
        print(f"{number}. [{finding['severity']}] {finding['component']}")
        print(f"   Resource   : {finding['resource']}")
        print(f"   Condition  : {finding['condition']}")

    print("-" * 65)
    print("RECOMMENDED INVESTIGATION")

    for number, action in enumerate(
        report["recommended_actions"], start=1
    ):
        print(f"{number}. {action}")

    print("-" * 65)
    print("NOTE: This report is based on simulated data.")
    print("Automated findings are not proof of root cause.")
    print("=" * 65)


def main():
    scenario_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "scenarios/nova_vm_error.json"
    )

    try:
        incident = load_incident(scenario_path)
        report = analyze_incident(incident)
        print_report(report)

        output_dir = Path("reports")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / (
            f"{report['incident_id']}-analysis.json"
        )

        with output_file.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print(f"\nReport saved to: {output_file}")

        return 1 if report["overall_status"] == "UNHEALTHY" else 0

    except (FileNotFoundError, json.JSONDecodeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
