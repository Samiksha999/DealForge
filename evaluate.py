
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "scenarios"
RESULTS_DIR = ROOT / "results"


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def read_json(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def run_multidocument_agent(scenario_path):
    ledger = read_csv(scenario_path / "revenue_ledger.csv")
    contracts = read_csv(scenario_path / "contract_register.csv")

    if not ledger or not contracts:
        raise ValueError(f"Missing records in {scenario_path}")

    invoice_totals = {}

    for row in ledger:
        customer = row["customer"]
        amount = float(row["invoice_amount"])

        invoice_totals[customer] = (
            invoice_totals.get(customer, 0.0) + amount
        )

    contract_limits = {
        row["customer"]: float(row["approved_contract_limit"])
        for row in contracts
    }

    predictions = []

    for customer, invoiced_amount in invoice_totals.items():
        if customer not in contract_limits:
            predictions.append({
                "customer": customer,
                "issue": "missing_contract",
                "invoiced_amount": round(invoiced_amount, 2),
                "contract_limit": None
            })
            continue

        limit = contract_limits[customer]

        if invoiced_amount > limit:
            predictions.append({
                "customer": customer,
                "issue": "contract_limit_exceeded",
                "invoiced_amount": round(invoiced_amount, 2),
                "contract_limit": round(limit, 2),
                "excess_amount": round(invoiced_amount - limit, 2)
            })

    return predictions


def evaluate_dataset():
    scenario_paths = sorted(DATA_DIR.glob("scenario_*"))

    if not scenario_paths:
        raise RuntimeError("No scenarios found.")

    results = []

    total_tp = 0
    total_fp = 0
    total_fn = 0

    print("\nDEALFORGE MULTI-DOCUMENT EVALUATION")
    print("=" * 55)

    for scenario_path in scenario_paths:

        predictions = run_multidocument_agent(scenario_path)

        truth = read_json(
            scenario_path / "ground_truth.json"
        )

        actual_exceptions = truth.get("contract_exceptions", [])

        actual = {
            (item["customer"], item.get("issue", "contract_limit_exceeded"))
            for item in actual_exceptions
        }

        predicted = {
            (item["customer"], item["issue"])
            for item in predictions
        }

        tp = len(predicted & actual)
        fp = len(predicted - actual)
        fn = len(actual - predicted)

        total_tp += tp
        total_fp += fp
        total_fn += fn

        correct = predicted == actual

        result = {
            "scenario": scenario_path.name,
            "scenario_type": truth.get("scenario_type", "unknown"),
            "predicted_exceptions": predictions,
            "actual_exception_count": len(actual),
            "predicted_exception_count": len(predicted),
            "true_positive": tp,
            "false_positive": fp,
            "false_negative": fn,
            "exact_match": correct
        }

        results.append(result)

        print(f"\n{scenario_path.name}")
        print(f"Actual exceptions: {len(actual)}")
        print(f"Predicted exceptions: {len(predicted)}")
        print(f"True positives: {tp}")
        print(f"False positives: {fp}")
        print(f"False negatives: {fn}")
        print(f"Exact match: {correct}")

    precision = (
        total_tp / (total_tp + total_fp)
        if total_tp + total_fp else 0
    )

    recall = (
        total_tp / (total_tp + total_fn)
        if total_tp + total_fn else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    summary = {
        "scenarios_evaluated": len(results),
        "true_positive": total_tp,
        "false_positive": total_fp,
        "false_negative": total_fn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "scenario_results": results
    }

    write_json(
        RESULTS_DIR / "multidocument_results.json",
        summary
    )

    print("\n" + "=" * 55)
    print("OVERALL RESULTS")
    print("=" * 55)
    print(f"Scenarios: {len(results)}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 score: {f1:.4f}")
    print("\nResults saved successfully.")


if __name__ == "__main__":
    evaluate_dataset()

