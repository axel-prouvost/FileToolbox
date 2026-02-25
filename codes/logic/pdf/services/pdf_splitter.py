"""PDF Splitter Service - Business logic for splitting PDF files."""

from typing import List, Tuple
from pathlib import Path
from pypdf import PdfReader, PdfWriter


class PdfSplitter:
    """
    Service for splitting a PDF file into multiple files based on page ranges.
    """

    def split_file(
        self,
        source_path: str,
        page_ranges: List[Tuple[int, int]],
        output_dir: str,
        basename: str,
    ) -> List[str]:
        """
        Split a PDF file into multiple files based on page ranges.
        
        Args:
            source_path: Path to the source PDF file
            page_ranges: List of (start, end) tuples (0-based, inclusive)
            output_dir: Directory where split PDFs will be saved
            basename: Base name for output files (e.g., "split_1_0-2.pdf")
            
        Returns:
            List of paths to created PDF files
            
        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source is invalid, has no pages, or ranges are invalid
            IOError: If existing output files cannot be deleted or new files cannot be written
            
        Note:
            If output files with the same name already exist, they will be deleted
            before creating new ones.
        """
        source = Path(source_path)

        # 1. Validate source file
        if not source.exists():
            raise FileNotFoundError(f"Source file not found: {source_path}")

        try:
            reader = PdfReader(source)
        except Exception as exc:
            raise ValueError(f"Invalid PDF file: {source_path}") from exc

        total_pages = len(reader.pages)
        if total_pages == 0:
            raise ValueError("Source PDF contains no pages.")

        if not page_ranges:
            raise ValueError("No page ranges provided.")

        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        created_files: List[str] = []

        # 2. Validate ranges and split
        for index, (start, end) in enumerate(page_ranges, start=1):
            if start < 0 or end < 0:
                raise ValueError("Page ranges must be non-negative.")
            if start > end:
                raise ValueError(f"Invalid range: start ({start}) > end ({end})")
            if end >= total_pages:
                raise ValueError(
                    f"Page range {start}-{end} exceeds total pages ({total_pages})"
                )

            writer = PdfWriter()

            for page_number in range(start, end + 1):
                writer.add_page(reader.pages[page_number])

            output_file = output_dir / f"{basename}_{index}_{start}-{end}.pdf"

            # 3. Delete existing file if it exists
            if output_file.exists():
                try:
                    output_file.unlink()
                except Exception as exc:
                    raise IOError(
                        f"Failed to delete existing output file: {output_file}"
                    ) from exc

            # 4. Write split PDF
            try:
                with output_file.open("wb") as f:
                    writer.write(f)
            except Exception as exc:
                raise IOError(f"Failed to write output file: {output_file}") from exc

            created_files.append(str(output_file))

        return created_files

