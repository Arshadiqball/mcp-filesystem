"""Filesystem tools jailed to one root directory."""
from __future__ import annotations
from pathlib import Path

class Root:
    def __init__(self, path: str) -> None:
        self.root = Path(path).resolve()
        if not self.root.is_dir():
            raise ValueError("root directory required")
    def _resolve(self, relative: str) -> Path:
        raw = str(relative).strip()
        if not raw or raw.startswith("/") or ".." in Path(raw).parts:
            raise PermissionError("path escapes the root")
        full = (self.root / raw).resolve()
        if self.root != full and self.root not in full.parents:
            raise PermissionError("path escapes the root")
        return full
    def write(self, relative: str, text: str) -> str:
        if text == "":
            raise ValueError("text required")
        path = self._resolve(relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return str(path.relative_to(self.root))
    def read(self, relative: str) -> str:
        path = self._resolve(relative)
        if not path.is_file():
            raise FileNotFoundError(relative)
        return path.read_text(encoding="utf-8")

def main() -> None:
    print("point Root at a directory you control")

if __name__ == "__main__":
    main()
