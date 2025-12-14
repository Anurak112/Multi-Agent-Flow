import os
import json

boxes_dir = r"c:\Users\user\OneDrive\Desktop\Multi agent learning\ai_system\boxes"
box_names = [d for d in os.listdir(boxes_dir) if d.startswith("box") and os.path.isdir(os.path.join(boxes_dir, d))]

readme_template = """# {box_name} Operating Manual

## Mission
[Describe the specific goal of this business unit]

## Agents
- **Manager**: Responsible for strategy.
- **Workers**: Execute specific tasks.
- **Developer**: Builds internal tools.

## Configuration
See `config.json` for adjustable parameters.

## Tools
Custom scripts should be placed in the `tools/` directory.
"""

default_config = {
    "active": True,
    "budget_allocation": 1000,
    "risk_tolerance": "medium",
    "goals": ["G1", "G2"]
}

for box in box_names:
    path = os.path.join(boxes_dir, box)
    print(f"Standardizing: {box}...")

    # 1. Create Directories
    os.makedirs(os.path.join(path, "tools"), exist_ok=True)
    os.makedirs(os.path.join(path, "data"), exist_ok=True)
    
    # 2. Touch init files
    with open(os.path.join(path, "tools", "__init__.py"), "w") as f: f.write("")
    
    # 3. Create README if missing
    readme_path = os.path.join(path, "README.md")
    if not os.path.exists(readme_path):
        with open(readme_path, "w") as f:
            f.write(readme_template.format(box_name=box))
            print(f"   + Created README.md")

    # 4. Create Config if missing
    config_path = os.path.join(path, "config.json")
    if not os.path.exists(config_path):
        with open(config_path, "w") as f:
            json.dump(default_config, f, indent=4)
            print(f"   + Created config.json")

print("Standardization Complete.")
