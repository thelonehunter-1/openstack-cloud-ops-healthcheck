from pathlib import Path

content = """# Incident Runbook: Nova VM ERROR and Compute Service DOWN

## Incident Metadata

- Incident ID: OS-INC-1001
- Severity: S2 (simulated classification)
- Environment: SIMULATED
- Instance: web-prod-03
- Compute Host: compute-02
- Nova Service: nova-compute
- Instance State: ERROR
- Compute Service Status: DOWN
- Root Cause: UNCONFIRMED

## 1. Incident Summary

A virtual machine is reported in ERROR state on compute-02.
The Nova Compute service is reported DOWN, and the attached
Neutron port is DOWN while its administrative state is UP.

These are observed symptoms. A confirmed root cause requires
further investigation.

## 2. Initial Investigation

### Step 1: Verify the Nova Compute service

    openstack compute service list --host compute-02

Check the service binary, host, status, and state.

### Step 2: Inspect the instance

    openstack server show web-prod-03

Review instance status, host, power state, task state, and
fault details if exposed.

### Step 3: Inspect instance events

    openstack server event list web-prod-03

Check for failed operations and event details if supported
by the installed OpenStack client and release.

### Step 4: Inspect the Neutron port

    openstack port list --server web-prod-03
    openstack port show <PORT_ID>

Review port status, admin state, binding host, VIF type,
network, subnet, and security groups.

### Step 5: Check the compute host

Run on compute-02 with authorized access:

    hostname
    uptime
    free -h
    df -h
    df -i
    ip addr
    ip route

Investigate resource exhaustion, disk issues, network problems,
unexpected reboot, maintenance, and hypervisor health.

### Step 6: Investigate Nova Compute

    systemctl status openstack-nova-compute
    journalctl -u openstack-nova-compute --since "1 hour ago"

Depending on RHOSP version and deployment architecture, Nova
may be containerized or managed through different service units.
Confirm the actual deployment before using these commands.

Possible log locations:

    /var/log/containers/nova_compute.log
    /var/log/nova/nova-compute.log

Investigate service startup, messaging, authentication,
database connectivity, hypervisor, and configuration errors.

## 3. Decision and Escalation

Do not restart services or recover the VM automatically.

Before remediation:
- Confirm the affected host and workloads
- Collect logs and instance fault details
- Check for maintenance or evacuation activity
- Assess impact on other instances
- Obtain approval according to operational procedures

Escalate to the OpenStack platform team if host or service
faults remain unresolved.

## 4. Recovery Validation

After approved remediation, verify:

    openstack compute service list --host compute-02
    openstack server show web-prod-03
    openstack port show <PORT_ID>

Confirm the compute service is healthy, the instance reaches
its expected state, the network port is operational, and
application connectivity is restored.

## 5. RCA Status

Current RCA: UNCONFIRMED

The simulated evidence identifies correlated symptoms but
does not establish the initiating fault.

A final RCA must document:
- Confirmed technical cause
- Supporting logs and events
- Corrective action taken
- Service restoration evidence
- Preventive actions
- Incident closure approval

## Training Disclaimer

This runbook is for simulated incident handling and learning.
Commands have not been validated against a live RHOSP cluster.
Service names, log paths, and CLI options can vary by release
and deployment architecture.
"""

path = Path("runbooks/nova-vm-error-investigation.md")
path.write_text(content, encoding="utf-8")
print(f"Created: {path.resolve()}")
print(f"Size: {path.stat().st_size} bytes")
