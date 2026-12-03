import json
import sys
from pathlib import Path
from datetime import datetime, timezone

DATA_FILE = Path(__file__).parent.parent / "mock-data" / "openstack-health.json"


def main():
    with DATA_FILE.open(encoding="utf-8-sig") as file:
        data = json.load(file)

    findings = []

    print("=" * 65)
    print("OPENSTACK CLOUD OPERATIONS HEALTH CHECK")
    print(datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))
    print("=" * 65)

    print("\n[1] Compute Services")
    for service in data["compute_services"]:
        if service["State"] != "up" or service["Status"] != "enabled":
            message = (
                f'ALERT: {service["Binary"]} on {service["Host"]} '
                f'is {service["State"]}, status={service["Status"]}'
            )
            print(message)
            findings.append(message)

    print("\n[2] Network Agents")
    for agent in data["network_agents"]:
        if not agent["Alive"]:
            message = (
                f'ALERT: {agent["Agent Type"]} on {agent["Host"]} is DOWN'
            )
            print(message)
            findings.append(message)

    print("\n[3] Block Storage Services")
    for service in data["volume_services"]:
        if service["State"] != "up":
            message = (
                f'ALERT: {service["Binary"]} on {service["Host"]} '
                f'is {service["State"]}'
            )
            print(message)
            findings.append(message)

    print("\n[4] Virtual Machines")
    for instance in data["instances"]:
        if instance["Status"] == "ERROR":
            message = (
                f'ALERT: VM {instance["Name"]} '
                f'({instance["ID"]}) is in ERROR state'
            )
            print(message)
            findings.append(message)

    print("\n" + "=" * 65)

    if findings:
        print(f"RESULT: UNHEALTHY - {len(findings)} issue(s) detected")
        return 1

    print("RESULT: HEALTHY - No issues detected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
