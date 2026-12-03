import json
from pathlib import Path
from datetime import datetime, timezone

source = Path("reports/OS-INC-1001-analysis.json")
destination = Path("reports/OS-INC-1001-RCA.md")

if not source.exists():
    raise FileNotFoundError(
        f"Analysis report missing: {source}. Run the analyzer first."
    )

with source.open("r", encoding="utf-8-sig") as file:
    report = json.load(file)

findings = report.get("findings", [])
actions = report.get("recommended_actions", [])

lines = [
    "# OpenStack Incident RCA Report",
    "",
    "> PRELIMINARY RCA - SIMULATED TRAINING INCIDENT",
    "",
    "## 1. Incident Details",
    "",
    f"- Incident ID: {report.get('incident_id', 'UNKNOWN')}",
    f"- Title: {report.get('title', 'UNKNOWN')}",
    f"- Environment: {report.get('environment', 'UNKNOWN')}",
    f"- Overall Status: {report.get('overall_status', 'UNKNOWN')}",
    f"- Report Generated: {datetime.now(timezone.utc).isoformat()}",
    "- Severity: S2 (training scenario classification)",
    "- Incident State: OPEN - INVESTIGATION REQUIRED",
    "",
    "## 2. Executive Summary",
    "",
    "Automated analysis detected abnormal states across Nova "
    "instance, Nova Compute service, and Neutron port components.",
    "",
    "The incident remains under investigation. The observed "
    "symptoms are correlated, but the initiating technical "
    "cause has not been established.",
    "",
    "## 3. Impact Assessment",
    "",
    "- Affected instance: web-prod-03",
    "- Compute host: compute-02",
    "- Potential impact: Instance availability and network connectivity",
    "- Actual application impact: NOT VERIFIED",
    "- Customer impact: NOT VERIFIED",
    "",
    "## 4. Diagnostic Findings",
    "",
]

for number, finding in enumerate(findings, start=1):
    lines.extend([
        f"### Finding {number}: {finding.get('component', 'UNKNOWN')}",
        "",
        f"- Resource: {finding.get('resource', 'UNKNOWN')}",
        f"- Severity: {finding.get('severity', 'UNKNOWN')}",
        f"- Observation: {finding.get('condition', 'UNKNOWN')}",
        "",
    ])

lines.extend([
    "## 5. Investigation Actions",
    "",
])

for number, action in enumerate(actions, start=1):
    lines.append(f"{number}. {action}")

lines.extend([
    "",
    "Additional investigation:",
    "",
    "- Correlate Nova service heartbeat and host logs",
    "- Review instance fault details and failed events",
    "- Check compute host resource and hypervisor health",
    "- Inspect Neutron port binding and network agent status",
    "- Determine whether symptoms share a common cause",
    "",
    "## 6. Root Cause Analysis",
    "",
    "**Status: UNCONFIRMED**",
    "",
    "The supplied training data does not contain enough "
    "evidence to establish the initiating fault.",
    "",
    "Do not classify the compute service failure as the confirmed "
    "root cause until supporting logs and events are reviewed.",
    "",
    "## 7. Recovery and Validation",
    "",
    "Recovery has NOT been performed in this simulation.",
    "",
    "After approved remediation, validate:",
    "",
    "- Nova Compute service health",
    "- Instance state and hypervisor placement",
    "- Neutron port status and binding",
    "- Application connectivity",
    "- Monitoring status and incident closure criteria",
    "",
    "## 8. Preventive Actions - Pending Investigation",
    "",
    "- Review compute service heartbeat monitoring",
    "- Alert on persistent instance ERROR states",
    "- Correlate compute host and network agent alerts",
    "- Maintain host recovery and escalation runbooks",
    "- Review incident evidence before closing the RCA",
    "",
    "## 9. Closure Criteria",
    "",
    "- Root cause established with supporting evidence",
    "- Recovery actions documented and approved",
    "- Instance and network functionality validated",
    "- Monitoring confirms service restoration",
    "- Preventive actions assigned to owners",
    "",
    "## Disclaimer",
    "",
    "This is a simulated OpenStack incident report generated "
    "from training data. No production infrastructure was "
    "accessed, modified, or recovered.",
    "",
])

destination.write_text("\n".join(lines), encoding="utf-8")

print(f"RCA report created: {destination.resolve()}")
print(f"Findings included: {len(findings)}")
print(f"Investigation actions included: {len(actions)}")
print("Root cause status: UNCONFIRMED")
