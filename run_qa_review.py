
from pathlib import Path
from agents.qa_review_agent import generate_qa_review

output_dir = Path("data/outputs")

requirement = (
    output_dir / "requirement_analysis.json"
).read_text(encoding="utf-8")

strategy = (
    output_dir / "test_strategy.json"
).read_text(encoding="utf-8")

defect_reports = []

for defect_id in ["BUG-101", "BUG-102", "BUG-103"]:
    report = (
        output_dir / f"{defect_id}_assessment.json"
    ).read_text(encoding="utf-8")

    defect_reports.append(report)

print("Generating consolidated QA Lead review...")

review = generate_qa_review(
    requirement,
    strategy,
    "\n".join(defect_reports)
)

review_file = output_dir / "qa_lead_review.json"

review_file.write_text(
    review.model_dump_json(indent=2),
    encoding="utf-8"
)

print("\n===== QA LEAD REVIEW =====")
print(review.model_dump_json(indent=2))

print(f"\nSaved: {review_file}")
