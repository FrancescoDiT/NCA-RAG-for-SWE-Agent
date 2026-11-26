from pathlib import Path
from typing import List, Dict, Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DOCS_DIR = PROJECT_ROOT / "docs"

RUFF_DOCS_DIR = DOCS_DIR / "ruff"

RUFF_FORMATTER_FILE = RUFF_DOCS_DIR / "formatter.md"
RUFF_LINTER_FILE = RUFF_DOCS_DIR / "linter.md"

SEMGREP_DOCS_DIR = DOCS_DIR / "semgrep"

SEMGREP_CLIDOCS_FILE = SEMGREP_DOCS_DIR / "semgrepCLI.md"

OUTPUT_DIR = PROJECT_ROOT / "output"
DEFAULT_CHUNKS_FILENAME = OUTPUT_DIR / "chunks.pkl"

DOCUMENTS: List[Dict[str, Any]] = [
    {"doc_id": "1",
     "tags": ["semgrep"],
     "text": SEMGREP_CLIDOCS_FILE.read_text(encoding="utf-8")},
    {"doc_id": "2",
     "tags": ["ruff", "check"],
     "text": RUFF_LINTER_FILE.read_text(encoding="utf-8")},
    {"doc_id": "3",
     "tags": ["ruff", "format"],
     "text": RUFF_FORMATTER_FILE.read_text(encoding="utf-8")},
]