"""
Thread-safe JSON Database driver for atomic reads and writes.
"""

import json
import os
import threading
from pathlib import Path
from typing import Any, Union, Dict, List


class JSONDatabase:
    _lock = threading.Lock()

    @classmethod
    def read_json(cls, file_path: Union[str, Path], default: Any = None) -> Any:
        """
        Thread-safe JSON file reader.
        Returns default if file doesn't exist or is corrupted.
        """
        if default is None:
            default = []

        path = Path(file_path)
        if not path.exists():
            cls.write_json(path, default)
            return default

        with cls._lock:
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                return default

    @classmethod
    def write_json(cls, file_path: Union[str, Path], data: Any) -> bool:
        """
        Thread-safe JSON file writer.
        Atomic write using temporary file to prevent corruption.
        """
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = path.with_suffix(".tmp")

        with cls._lock:
            try:
                with open(temp_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                temp_path.replace(path)
                return True
            except Exception as e:
                if temp_path.exists():
                    try:
                        temp_path.unlink()
                    except Exception:
                        pass
                print(f"Error writing to JSON database {file_path}: {e}")
                return False
