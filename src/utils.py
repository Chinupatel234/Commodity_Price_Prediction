# Utility function for commodity price prediction pipeline
import json
from pathlib import Path

def get_project_root():
    # Gets the project root directory based on current working directory and handles execution with the help of different files in the project structure.
    current_path = Path.cwd()
    if current_path.name == "src":
        return current_path.parent
    return current_path


def load_notebook_code(filename):
    # Loads code from a notebook and returns code string.
    project_root = get_project_root()
    notebook_path = project_root / "src" / filename
    
    if not notebook_path.exists():
        raise FileNotFoundError(f"Notebook not found: {notebook_path}")
    
    with open(notebook_path, "r", encoding="utf-8") as f:
        notebook_data = json.load(f)
    
    # Extract and merge all code cells
    code_parts = []
    for cell in notebook_data.get("cells", []):
        if cell.get("cell_type") == "code":
            cell_source = "".join(cell.get("source", []))
            if cell_source.strip():
                code_parts.append(cell_source)
    
    return "\n".join(code_parts)
