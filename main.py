
import json
from pathlib import Path

from agents.requirement_agent import analyse_requirement
from agents.strategy_agent import generate_test_strategy
from agents.defect_agent import triage_defect


OUTPUT_DIR = Path("data/outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def save_result(filename, result):
    path = OUTPUT_DIR / filename
    path.write_text(
        result.model_dump_json(indent=2),
        encoding="utf-8"
    )
    print(f"Saved: {path}")


# 1. Requirement analysis
requirement = Path(
    "data/requirements/ecommerce_checkout.txt"
).read_text(encoding="utf-8")

analysis = analyse_requirement(requirement)
save_result("requirement_analysis.json", analysis)


# 2. Test strategy
strategy = generate_test_strategy(
    analysis.model_dump_json(indent=2)
)
save_result("test_strategy.json", strategy)


# 3. Defect triage
defects = json.loads(
    Path("data/defects/sample_defects.json").read_text(
        encoding="utf-8"
    )
)

for defect in defects:
    assessment = triage_defect(defect)

    filename = f"{defect['defect_id']}_assessment.json"
    save_result(filename, assessment)

    print("\n", assessment.model_dump_json(indent=2))
