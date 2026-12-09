
import json
from pathlib import Path

from agents.defect_agent import triage_defect

# Read sample defects
input_file = Path("data/defects/sample_defects.json")

defects = json.loads(
    input_file.read_text(encoding="utf-8")
)

output_dir = Path("data/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

# Analyse each defect
for defect in defects:

    print(f"\nAnalysing {defect['defect_id']}...")

    assessment = triage_defect(defect)

    # Save individual defect assessment
    output_file = output_dir / (
        f"{defect['defect_id']}_assessment.json"
    )

    output_file.write_text(
        assessment.model_dump_json(indent=2),
        encoding="utf-8"
    )

    print(assessment.model_dump_json(indent=2))
    print(f"Saved: {output_file}")

print("\nAll defect assessments completed!")
