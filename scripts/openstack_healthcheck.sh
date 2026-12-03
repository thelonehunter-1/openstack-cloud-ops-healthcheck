#!/usr/bin/env bash
set -uo pipefail

MODE="${1:-live}"
DATA_FILE="/work/mock-data/openstack-health.json"
ISSUES=0

report_alerts() {
    local output="$1"

    if [[ -n "$output" ]]; then
        printf '%s\n' "$output"
        local count
        count=$(printf '%s\n' "$output" | wc -l)
        ISSUES=$((ISSUES + count))
    fi
}

echo "=============================================="
echo "OPENSTACK OPERATIONS HEALTH CHECK"
date -u '+%Y-%m-%d %H:%M UTC'
echo "Mode: $MODE"
echo "=============================================="

if ! command -v jq >/dev/null 2>&1; then
    echo "ERROR: jq is required"
    exit 2
fi

if [[ "$MODE" == "--mock" ]]; then

    if [[ ! -f "$DATA_FILE" ]]; then
        echo "ERROR: Mock health data not found: $DATA_FILE"
        exit 2
    fi

    echo
    echo "[1] Compute Services"

    output=$(jq -r '
        .compute_services[]
        | select(.State != "up" or .Status != "enabled")
        | "ALERT: \(.Binary) on \(.Host) is \(.State) / \(.Status)"
    ' "$DATA_FILE") || exit 2

    report_alerts "$output"

    echo
    echo "[2] Network Agents"

    output=$(jq -r '
        .network_agents[]
        | select(.Alive != true)
        | .["Agent Type"] as $type | "ALERT: \($type) on \(.Host) is DOWN"
    ' "$DATA_FILE") || exit 2

    report_alerts "$output"

    echo
    echo "[3] Block Storage"

    output=$(jq -r '
        .volume_services[]
        | select(.State != "up")
        | "ALERT: \(.Binary) on \(.Host) is \(.State)"
    ' "$DATA_FILE") || exit 2

    report_alerts "$output"

    echo
    echo "[4] Virtual Machines"

    output=$(jq -r '
        .instances[]
        | select(.Status == "ERROR")
        | "ALERT: VM \(.Name) is in ERROR"
    ' "$DATA_FILE") || exit 2

    report_alerts "$output"

elif [[ "$MODE" == "live" ]]; then

    if ! command -v openstack >/dev/null 2>&1; then
        echo "ERROR: OpenStack CLI is not installed"
        exit 2
    fi

    if ! openstack token issue >/dev/null 2>&1; then
        echo "ERROR: OpenStack authentication failed"
        exit 2
    fi

    echo
    echo "[1] Compute Services"

    output=$(openstack compute service list -f json | jq -r '
        .[]
        | select(.State != "up" or .Status != "enabled")
        | "ALERT: \(.Binary) on \(.Host) is \(.State) / \(.Status)"
    ') || exit 2

    report_alerts "$output"

    echo
    echo "[2] Network Agents"

    output=$(openstack network agent list -f json | jq -r '
        .[]
        | select(.Alive != true and .Alive != ":-)")
        | "ALERT: .[\u0022Agent Type\u0022] on \(.Host) is DOWN"
    ') || exit 2

    report_alerts "$output"

    echo
    echo "[3] Block Storage"

    output=$(openstack volume service list -f json | jq -r '
        .[]
        | select(.State != "up")
        | "ALERT: \(.Binary) on \(.Host) is \(.State)"
    ') || exit 2

    report_alerts "$output"

    echo
    echo "[4] Virtual Machines"

    output=$(openstack server list --all-projects -f json | jq -r '
        .[]
        | select(.Status == "ERROR")
        | "ALERT: VM \(.Name) (\(.ID)) is in ERROR"
    ') || exit 2

    report_alerts "$output"

else
    echo "Usage: $0 [live|--mock]"
    exit 2
fi

echo
echo "=============================================="

if [[ "$ISSUES" -gt 0 ]]; then
    echo "RESULT: UNHEALTHY - $ISSUES issue(s) detected"
    exit 1
else
    echo "RESULT: HEALTHY - no issues detected"
    exit 0
fi
