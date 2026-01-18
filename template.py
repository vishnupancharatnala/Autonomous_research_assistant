import os
from pathlib import Path
import logging

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s]: %(message)s'
)

list_of_paths = [
    # Root files
    "README.md",
    "requirements.txt",

    # Config
    "config",
    "config/config.properties",

    # Data
    "data",
    "data/papers_cache.json",

    # Source package
    "src",
    "src/__init__.py",
    "src/agent.py",
    "src/retriever.py",
    "src/summarizer.py",
    "src/fetcher.py",
    "src/utils",
    "src/pipeline.py",

    # API inside src
    "src/api",
    "src/api/__init__.py",
    "src/api/main.py",
    "src/api/schemas.py",

    # Notebooks
    "notebooks",
    "notebooks/demo.ipynb",

    # Tests
    "tests",
    "tests/test_fetcher.py",
    "tests/test_retriever.py",
    "tests/test_summarizer.py",
    "tests/test_pipeline.py",
]

for path_str in list_of_paths:
    path = Path(path_str)

    # File
    if path.suffix:
        os.makedirs(path.parent, exist_ok=True)
        if not path.exists():
            path.touch()
            logging.info(f"Created file: {path}")
        else:
            logging.info(f"File already exists: {path}")

    # Directory
    else:
        os.makedirs(path, exist_ok=True)
        logging.info(f"Created directory: {path}")
