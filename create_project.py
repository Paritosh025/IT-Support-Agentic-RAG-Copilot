from pathlib import Path

# Currently, the root directory is set to the current working directory. 
root = Path(".")

# Folder to cretae

folders = [
    "app/api",
    "app/core",
    "app/rag",
    "app/services",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]

# Files to create
files = [
    "app/main.py",
    "ingest_sample_kb.py",
    "requirements.txt",
    "run.py",
    ".env",
]

# Create folders, this is for the project structure. It will create the folders if they don't exist.
for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)


# Create files, this is for the project structure. It will create the files if they don't exist.
for file in files:
    (root / file).touch(exist_ok=True)



print("Project structure created successfully.")