
import csv
import json
import random
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "data" / "scenarios"


def generate_scenario(scenario_id, seed):
    rng = random.Random(seed)

    company_names = [
        "Northstar Analytics",
        "Vertex Components",
        "BluePeak Systems",
        "CedarWorks Industries",
        "Meridian Technologies"
    ]

    company = company_names[scenario_id - 1]

    invoices = []

    for invoice_id in range(1, 9):
        amount = rng.randint(5000, 20000)

        invoices.append({
            "invoice_id": f"INV-{invoice_id:03d}",
            "customer": f"Customer_{invoice_id}",
            "invoice_amount": amount
        })

    actual_revenue = sum(
        invoice["invoice_amount"] for invoice in invoices
    )

    # Introduce a controlled reporting discrepancy.
    discrepancy = rng.choice([-15000, -10000, 10000, 15000])

    reported_revenue = actual_revenue + discrepancy

    scenario_dir = OUTPUT_DIR / f"scenario_{scenario_id:03d}"
    scenario_dir.mkdir(parents=True, exist_ok=True)

    # Save the invoice ledger.
    with open(
        scenario_dir / "revenue_ledger.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "invoice_id",
                "customer",
                "invoice_amount"
            ]
        )

        writer.writeheader()
        writer.writerows(invoices)

    # Save the company financial summary.
    summary = {
        "company": company,
        "reporting_period": "FY2026",
        "reported_revenue": reported_revenue,
        "currency": "USD"
    }

    with open(
        scenario_dir / "company_summary.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(summary, file, indent=4)

    # Keep evaluation ground truth separate.
    ground_truth = {
        "company": company,
        "actual_revenue_from_ledger": actual_revenue,
        "reported_revenue": reported_revenue,
        "discrepancy": discrepancy,
        "issue_present": discrepancy != 0,
        "expected_finding": (
            "Reported revenue does not match "
            "the total of the invoice ledger."
        )
    }

    with open(
        scenario_dir / "ground_truth.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(ground_truth, file, indent=4)

    return ground_truth


def generate_dataset(number_of_scenarios=5):

    results = []

    for scenario_id in range(1, number_of_scenarios + 1):

        result = generate_scenario(
            scenario_id,
            seed=2026 + scenario_id
        )

        results.append(result)

    print(f"\nGenerated {len(results)} scenarios successfully.")

    for result in results:
        print(
            f"{result['company']}: "
            f"Revenue discrepancy = "
            f"${result['discrepancy']:,}"
        )


if __name__ == "__main__":
    generate_dataset()
