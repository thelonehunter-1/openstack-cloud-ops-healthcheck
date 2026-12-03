import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run_step(title, command):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True
    )

    return result.returncode


def main():
    print("OPENSTACK CLOUD OPERATIONS TOOLKIT")
    print("Incident OS-INC-1001 | SIMULATED")

    analyzer_code = run_step(
        "STEP 1: INCIDENT DIAGNOSTICS",
        [sys.executable, "diagnostics/incident_analyzer.py"]
    )

    if analyzer_code not in (0, 1):
        print("Analyzer execution failed.")
        return 2

    test_code = run_step(
        "STEP 2: AUTOMATED TESTS",
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests/phase2",
            "-p",
            "test_*.py",
            "-v"
        ]
    )

    if test_code != 0:
        print("Automated tests failed. RCA generation skipped.")
        return 2

    rca_code = run_step(
        "STEP 3: RCA REPORT GENERATION",
        [sys.executable, "scripts/generate_rca.py"]
    )

    if rca_code != 0:
        print("RCA report generation failed.")
        return 2

    print("\n" + "=" * 65)
    print("WORKFLOW COMPLETED SUCCESSFULLY")
    print("Incident classification: UNHEALTHY")
    print("Root cause: UNCONFIRMED")
    print("Tests: PASSED")
    print("RCA: GENERATED")
    print("=" * 65)

    return 0


if __name__ == "__main__":
    sys.exit(main())
