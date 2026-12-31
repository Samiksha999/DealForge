
import csv
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCENARIOS_DIR = PROJECT_ROOT / "data" / "scenarios"


def validate_scenario(scenario_path):

    scenario_path = Path(scenario_path)

    ledger_path = scenario_path / "revenue_ledger.csv"
    summary_path = scenario_path / "company_summary.json"
    truth_path = scenario_path / "ground_truth.json"

    # Check required files.
    for file_path in [ledger_path, summary_path, truth_path]:
        if not file_path.exists():
            return {
                "scenario": scenario_path.name,
                "valid": False,
                "error": f"Missing file: {file_path.name}"
            }

    # Read invoice records.
    with open(ledger_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        invoices = list(reader)

    # Read company summary.
    with open(summary_path, encoding="utf-8") as file:
        summary = json.load(file)

    # Read ground truth.
    with open(truth_path, encoding="utf-8") as file:
        truth = json.load(file)

    # Independently calculate revenue.
    calculated_revenue = sum(
        int(invoice["invoice_amount"])
        for invoice in invoices
    )

    reported_revenue = int(summary["reported_revenue"])

    calculated_discrepancy = (
        reported_revenue - calculated_revenue
    )

    # Validate ground truth.
    checks = {
        "ledger_matches_ground_truth": (
            calculated_revenue
            == truth["actual_revenue_from_ledger"]
        ),
        "summary_matches_ground_truth": (
            reported_revenue
            == truth["reported_revenue"]
        ),
        "discrepancy_is_correct": (
            calculated_discrepancy
            == truth["discrepancy"]
        ),
        "issue_flag_is_correct": (
            (calculated_discrepancy != 0)
            == truth["issue_present"]
        )
    }

    valid = all(checks.values())

    return {
        "scenario": scenario_path.name,
        "company": summary["company"],
        "calculated_revenue": calculated_revenue,
        "reported_revenue": reported_revenue,
        "discrepancy": calculated_discrepancy,
        "checks": checks,
        "valid": valid
    }


def validate_dataset():

    scenario_paths = sorted(SCENARIOS_DIR.glob("scenario_*"))

    if not scenario_paths:
        print("No scenarios found. Run the generator first.")
        return

    results = [
        validate_scenario(path)
        for path in scenario_paths
    ]

    print("\nDEALFORGE VALIDATION REPORT")
    print("=" * 45)

    for result in results:

        print(f"\nScenario: {result['scenario']}")

        if result["valid"]:
            print("Status: PASSED")
            print(f"Company: {result['company']}")
            print(f"Calculated revenue: ${result['calculated_revenue']:,}")
            print(f"Reported revenue: ${result['reported_revenue']:,}")
            print(f"Discrepancy: ${result['discrepancy']:,}")

        else:
            print("Status: FAILED")
            print(result.get("error", result.get("checks")))

    passed = sum(result["valid"] for result in results)

    print("\n" + "=" * 45)
    print(f"Total scenarios: {len(results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {len(results) - passed}")


if __name__ == "__main__":
    validate_dataset()
