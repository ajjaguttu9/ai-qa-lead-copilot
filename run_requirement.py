
import json
from pathlib import Path

from agents.requirement_agent import analyse_requirement

# Read sample requirement
requirement_file = Path(
    "data/requirements/ecommerce_checkout.txt"
)

requirement = requirement_file.read_text(
    encoding="utf-8"
)

# Run Requirement Analysis Agent
print("Running Requirement Analysis Agent...")

analysis = analyse_requirement(requirement)

# Display result
print("\n===== REQUIREMENT ANALYSIS =====")
print(analysis.model_dump_json(indent=2))

# Save JSON output
output_dir = Path("data/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "requirement_analysis.json"

output_file.write_text(
    analysis.model_dump_json(indent=2),
    encoding="utf-8"
)

print(f"\nJSON saved successfully: {output_file}")
