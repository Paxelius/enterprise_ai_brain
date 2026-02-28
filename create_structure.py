import os

# Folder structure
folders = [
    "app/api/endpoints",
    "app/core",
    "app/models",
    "app/services",
    "app/utils",
    "data/raw",
    "data/processed",
    "logs",
    "tests"
]

# Files to create with optional default content
files = {
    "main.py": "from fastapi import FastAPI\n\napp = FastAPI()\n\n@app.get('/')\ndef read_root():\n    return {'Hello': 'World'}\n",
    "requirements.txt": "fastapi\nuvicorn\n",
    "app/__init__.py": "",
    "app/api/__init__.py": "",
    "app/api/endpoints/__init__.py": "",
    "app/api/endpoints/root.py": "from fastapi import APIRouter\n\nrouter = APIRouter()\n\n@router.get('/')\ndef root():\n    return {'Hello': 'World'}\n",
    "app/api/dependencies.py": "",
    "app/core/__init__.py": "",
    "app/core/config.py": "# Config variables (API keys, paths, etc.)\n",
    "app/core/logger.py": "# Logging setup\n",
    "app/models/__init__.py": "",
    "app/models/ml_models.py": "# ML models go here\n",
    "app/services/__init__.py": "",
    "app/services/embeddings.py": "# Embedding functions go here\n",
    "app/utils/__init__.py": "",
    "app/utils/helpers.py": "# Helper functions go here\n",
    "tests/test_root.py": "def test_root():\n    assert 1 + 1 == 2\n"
}

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for filepath, content in files.items():
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

print("Project structure created successfully!")