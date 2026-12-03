# OpenStack Cloud Operations Health Check Lab

## Project Overview

A self-directed OpenStack operations learning lab built to practice cloud infrastructure health checks, incident detection, troubleshooting documentation, and basic automation.

This project uses representative mock OpenStack service and instance data. It is not connected to a production OpenStack or Red Hat OpenStack Platform (RHOSP) environment.

## Components Checked

- Nova Compute services
- Neutron network agents
- Cinder block storage services
- OpenStack virtual machine instance states

## Project Structure

```text
openstacks-ops/
+-- mock-data/
¦   +-- openstack-health.json
+-- scripts/
¦   +-- healthcheck.py
¦   +-- openstack_healthcheck.sh
+-- runbooks/
¦   +-- incident-troubleshooting.md
+-- evidence/
+-- README.md
## Requirements
- Windows 11 / PowerShell
- Docker Desktop
- Python 3
- Bash and jq inside Alpine container

## Run Bash Health Check
```powershell
docker run --rm -v "${PWD}:/work" alpine sh -c "apk add --no-cache bash jq && bash /work/scripts/openstack_healthcheck.sh --mock"
```

## Run Python Health Check
```powershell
py .\scripts\healthcheck.py
```

## Troubleshooting Runbook
See runbooks/incident-troubleshooting.md for Nova Compute, Neutron DHCP agent, and VM ERROR troubleshooting examples.

## Live OpenStack Mode
```bash
bash scripts/openstack_healthcheck.sh live
```
Live mode requires the OpenStack CLI, valid credentials, API connectivity, and appropriate permissions. It has not been tested against a live OpenStack/RHOSP environment.

## Skills Practiced
- Bash and Python scripting
- JSON parsing using jq
- OpenStack Nova, Neutron, and Cinder health-check concepts
- VM status investigation
- Incident detection and runbook documentation
- Docker-based Linux script execution on Windows

## Limitations
This is a self-directed learning lab using simulated data. It does not perform production remediation, provisioning, migration, Ceph administration, TripleO operations, or live monitoring. It demonstrates foundational cloud operations knowledge, not production OpenStack administration experience.
