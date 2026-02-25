"""CSV Reader Service - Business logic for reading CSV files with different separators."""

import csv
from typing import List, Optional
from pathlib import Path


class CsvReader:
    """Service for reading CSV files with configurable separators."""

    SEPARATOR_MAP = {
        "comma": ",",
        "semicolon": ";",
        "tab": "\t",
        "space": " ",
        "pipe": "|",
    }

    def __init__(self, encoding: str = "utf-8") -> None:
        """
        Initialize the CSV reader.

        Args:
            encoding: File encoding to use (default: utf-8)
        """
        self.encoding = encoding

    def get_separator(self, separator_name: str) -> str:
        """
        Get the actual separator character from a separator name.

        Args:
            separator_name: Name of the separator (e.g., "comma", "tab", or custom character)

        Returns:
            The separator character

        Raises:
            ValueError: If separator is invalid (newline character)
        """
        # Check if it's a predefined separator
        if separator_name.lower() in self.SEPARATOR_MAP:
            return self.SEPARATOR_MAP[separator_name.lower()]

        # Handle special cases
        if separator_name.lower() == "newline":
            raise ValueError("Newline cannot be used as a CSV separator.")

        # Validate that separator is not a newline
        if separator_name in ["\n", "\r", "\r\n"]:
            raise ValueError("Separator cannot be a newline character.")

        # Return as-is (could be a custom character like ';', ',', etc.)
        return separator_name

    def read_csv(
        self, file_path: str, separator: str, max_rows: Optional[int] = None
    ) -> List[List[str]]:
        """
        Read a CSV file with the specified separator.

        Args:
            file_path: Path to the CSV file
            separator: Separator character or name (e.g., ",", ";", "tab", "comma")
            max_rows: Maximum number of rows to read (None for all rows)

        Returns:
            List of rows, where each row is a list of strings

        Raises:
            FileNotFoundError: If the file doesn't exist
            ValueError: If the file cannot be read or is invalid, or separator is invalid
            IOError: If there's an error reading the file
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"CSV file not found: {file_path}")

        # Get the actual separator character
        actual_separator = self.get_separator(separator)

        try:
            rows: List[List[str]] = []

            # Try different encodings if utf-8 fails
            encodings = [self.encoding, "utf-8-sig", "latin-1", "cp1252"]

            for enc in encodings:
                try:
                    with path.open("r", encoding=enc, newline="") as file:
                        # Use csv.reader for proper handling of quoted fields
                        if actual_separator == " ":
                            # For space separator, use split() as csv module doesn't handle spaces well
                            for line_num, line in enumerate(file, 1):
                                if max_rows is not None and len(rows) >= max_rows:
                                    break

                                # Remove trailing newline
                                line = line.rstrip("\n\r")

                                # Skip empty lines
                                if not line.strip():
                                    continue

                                # Split by whitespace
                                row = line.split()
                                rows.append(row)
                        else:
                            # Use csv.reader for proper parsing of quoted fields
                            reader = csv.reader(file, delimiter=actual_separator)
                            for line_num, row in enumerate(reader, 1):
                                if max_rows is not None and len(rows) >= max_rows:
                                    break

                                # Skip completely empty rows (but keep rows with empty strings)
                                if not any(cell.strip() for cell in row):
                                    continue

                                rows.append(row)

                    # Successfully read with this encoding
                    break
                except UnicodeDecodeError:
                    # Try next encoding
                    continue
            else:
                # All encodings failed
                raise ValueError(f"Could not decode CSV file with any supported encoding: {file_path}")

            if not rows:
                raise ValueError(f"CSV file is empty: {file_path}")

            return rows

        except FileNotFoundError:
            raise
        except ValueError:
            raise
        except (OSError, PermissionError) as exc:
            raise IOError(f"Error reading CSV file: {file_path}") from exc
        except Exception as exc:
            raise IOError(f"Error reading CSV file: {file_path}") from exc

