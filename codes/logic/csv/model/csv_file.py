"""CSV File Model - Represents a CSV file."""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class CsvFile:
    """Represents a CSV file with its metadata."""

    path: Path
    separator: Optional[str] = None
    encoding: Optional[str] = None

    def exists(self) -> bool:
        """Check if the CSV file exists."""
        return self.path.exists()

    def get_size(self) -> int:
        """Get the file size in bytes."""
        if not self.exists():
            return 0
        return self.path.stat().st_size

