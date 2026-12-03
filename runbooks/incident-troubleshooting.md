# OpenStack Cloud Operations - Incident Runbook

## Environment
OpenStack / RHOSP operations reference
Scope: L1/L2 monitoring, investigation, remediation, verification
Note: This is a training runbook. No production environment is connected.

---

## Incident 1: Nova Compute Service DOWN

### Alert
nova-compute on compute-02 is DOWN.

### Impact
- New VM scheduling on the affected compute host may fail.
- Existing VMs may continue running, but management operations could be impaired.
- VM recovery or evacuation may be needed if the host itself has failed.

### Investigation
1. Check compute service status:
   openstack compute service list --service nova-compute

2. Check hypervisor inventory:
   openstack hypervisor list

3. On the affected host:
   systemctl status openstack-nova-compute
   journalctl -u openstack-nova-compute -n 100 --no-pager

4. Check resource pressure:
   free -m
   df -h
   top

### Possible Causes
- Nova compute process stopped
- RabbitMQ or message queue connectivity failure
- Hypervisor connectivity issue
- Disk or memory pressure
- Configuration or certificate issue

### Remediation
- Identify the root cause before restarting the service.
- If service failure is confirmed and restart is approved:
  systemctl restart openstack-nova-compute

### Verification
- Recheck compute service state.
- Confirm service is UP and enabled.
- Verify VM scheduling and instance state.

---

## Incident 2: Neutron DHCP Agent DOWN

### Alert
DHCP agent on compute-02 is DOWN.

### Impact
- DHCP-managed network connectivity may be affected.
- Newly created or restarted instances may fail to obtain IP configuration.
- Existing instances may retain connectivity temporarily depending on lease and network state.

### Investigation
1. Check network agent state:
   openstack network agent list

2. Check network and subnet:
   openstack network list
   openstack subnet list

3. On the network node:
   systemctl status neutron-dhcp-agent
   journalctl -u neutron-dhcp-agent -n 100 --no-pager

4. Check namespaces and interfaces:
   ip netns
   ip addr
   ip route

### Possible Causes
- DHCP agent process failure
- Network namespace or interface issue
- OVS connectivity problem
- Configuration or message queue failure

### Remediation
- Investigate logs and network dependencies.
- Restart only after identifying the fault and obtaining approval:
  systemctl restart neutron-dhcp-agent

### Verification
- Confirm agent is alive.
- Verify DHCP namespace and interfaces.
- Test VM IP assignment and connectivity.

---

## Incident 3: VM in ERROR State

### Alert
db-server-01 is in ERROR state.

### Impact
- VM workload may be unavailable.
- Application or database services may be impacted.
- Recovery may require compute, image, storage, or network investigation.

### Investigation
1. Inspect instance:
   openstack server show db-server-01

2. Review console output:
   openstack console log show db-server-01

3. Inspect compute service and host:
   openstack compute service list
   openstack hypervisor list

4. Check attached volumes:
   openstack server volume list db-server-01

5. Review relevant Nova and libvirt logs on the compute host.

### Possible Causes
- Scheduling failure
- Image boot failure
- Resource exhaustion
- Volume attachment problem
- Networking or hypervisor issue

### Remediation
- Identify failure stage and root cause.
- Confirm workload impact and recovery plan.
- Rebuild, restart, or evacuate only when justified and approved.
- Protect attached persistent storage before destructive operations.

### Verification
- Confirm instance reaches ACTIVE.
- Check console output and IP address.
- Verify application connectivity.
- Record incident resolution and root cause.

---

## Operational Principles
- Assess impact before remediation.
- Collect logs and evidence before restarting services.
- Follow incident severity and SLA requirements.
- Use approved change procedures for recovery actions.
- Validate service health after remediation.
- Document root cause, action taken, and preventive measures.
