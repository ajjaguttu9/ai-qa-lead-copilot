
from pathlib import Path
from agents.strategy_agent import generate_test_strategy

# Read existing requirement analysis
input_file = Path(
    "data/outputs/requirement_analysis.json"
)

analysis = input_file.read_text(encoding="utf-8")

print("Running Test Strategy Generator...")

# Generate strategy
strategy = generate_test_strategy(analysis)

# Save output
output_dir = Path("data/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "test_strategy.json"

output_file.write_text(
    strategy.model_dump_json(indent=2),
    encoding="utf-8"
)

print("\n===== TEST STRATEGY =====")
print(strategy.model_dump_json(indent=2))

print(f"\nStrategy saved successfully: {output_file}")
