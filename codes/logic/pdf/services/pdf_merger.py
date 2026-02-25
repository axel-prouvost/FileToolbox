"""PDF Merger Service - Business logic for merging PDF files."""

from typing import List
from pathlib import Path
from pypdf import PdfReader, PdfWriter

class PdfMerger:
    """
    Service for merging multiple PDF files into a single PDF.
    """

    def merge_files(self, file_paths: List[str], output_path: str) -> None:
        """
        Merge multiple PDF files into a single PDF.

        Args:
            file_paths: List of paths to PDF files to merge (in order)
            output_path: Path where the merged PDF should be saved

        Raises:
            FileNotFoundError: If any input file doesn't exist
            ValueError: If any file is not a valid PDF
            IOError: If output file cannot be written
        """
        if not file_paths:
            raise ValueError("No PDF files provided for merging.")

        writer = PdfWriter()

        for file_path in file_paths:
            path = Path(file_path)

            # 1. Validate file existence
            if not path.exists():
                raise FileNotFoundError(f"File not found: {file_path}")

            # 2. Validate PDF and read pages
            try:
                reader = PdfReader(path)
            except Exception as exc:
                raise ValueError(f"Invalid PDF file: {file_path}") from exc

            if not reader.pages:
                raise ValueError(f"PDF contains no pages: {file_path}")

            # 3. Add pages to writer
            for page in reader.pages:
                writer.add_page(page)

        # 4. Write merged PDF
        try:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            with output_path.open("wb") as output_file:
                writer.write(output_file)

        except Exception as exc:
            raise IOError(f"Failed to write output PDF: {output_path}") from exc

