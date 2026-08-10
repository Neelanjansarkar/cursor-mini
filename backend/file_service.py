import os

WORKSPACE_DIR = os.path.join(os.path.dirname(__file__), "..", "workspace")

def list_files() -> list[str]:
    return [f for f in os.listdir(WORKSPACE_DIR) if os.path.isfile(os.path.join(WORKSPACE_DIR, f))]

def read_file(filename: str) -> str:
    path = _safe_path(filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(filename: str, content: str) -> None:
    path = _safe_path(filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def _safe_path(filename: str) -> str:
    """Prevent path traversal (e.g. filename='../../etc/passwd')."""
    safe_name = os.path.basename(filename)
    return os.path.join(WORKSPACE_DIR, safe_name)