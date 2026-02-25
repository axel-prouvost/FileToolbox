"""PDF Tools Controller - Coordinates between view and business logic."""

from typing import List
from pathlib import Path
from pypdf import PdfReader

from codes.logic.pdf.services.page_range_parser import PageRangeParser
from codes.logic.pdf.services.pdf_compressor import PdfCompressor
from codes.logic.pdf.services.pdf_merger import PdfMerger
from codes.logic.pdf.services.pdf_splitter import PdfSplitter


class PdfToolsController:
    """
    Controller for PDF Tools operations.

    This controller coordinates between the view layer and the business logic layer.
    It does not contain business logic itself - that belongs in the logic/services layer.
    """

    def __init__(self) -> None:
        """Initialize the controller with required services."""
        self.pdf_merger = PdfMerger()
        self.pdf_splitter = PdfSplitter()
        self.pdf_compressor = PdfCompressor()
        self.range_parser = PageRangeParser()

    def merge_pdfs(self, file_paths: List[str], output_path: str) -> None:
        """
        Merge multiple PDF files into a single PDF.

        Args:
            file_paths: List of paths to PDF files to merge (in order)
            output_path: Path where the merged PDF should be saved

        Note:
            This method delegates to the PdfMerger service in the logic layer.
            The actual PDF merging logic is in codes/logic/pdf/services/pdf_merger.py
        """
        # TODO: Add input validation
        # TODO: Handle errors and show messages to user via view
        # TODO: Update view with progress/status
        self.pdf_merger.merge_files(file_paths, output_path)

    def split_pdf(
        self,
        source_path: str,
        ranges_text: str,
        output_dir: str,
        basename: str,
    ) -> None:
        """
        Split a PDF file into multiple files based on page ranges.

        Args:
            source_path: Path to the source PDF file
            ranges_text: Page ranges string (e.g., "1-3,5,7-")
            output_dir: Directory where split PDFs should be saved
            basename: Base name for output files (e.g., "split_1_1-3.pdf")

        Note:
            This method delegates to PdfSplitter and PageRangeParser services.
            The actual PDF splitting logic is in:
            - codes/logic/pdf/services/pdf_splitter.py
            - codes/logic/pdf/services/page_range_parser.py
        """
        # Validate inputs
        if not source_path or not source_path.strip():
            raise ValueError("Source PDF path is required.")
        if not ranges_text or not ranges_text.strip():
            raise ValueError("Page ranges are required.")
        if not output_dir or not output_dir.strip():
            raise ValueError("Output directory is required.")
        if not basename or not basename.strip():
            raise ValueError("Output file base name is required.")

        # Get page count from PDF
        source = Path(source_path)
        if not source.exists():
            raise FileNotFoundError(f"Source file not found: {source_path}")

        try:
            reader = PdfReader(source)
            max_pages = len(reader.pages)
        except Exception as exc:
            raise ValueError(f"Invalid PDF file: {source_path}") from exc

        if max_pages == 0:
            raise ValueError("Source PDF contains no pages.")

        # Parse page ranges
        page_ranges = self.range_parser.parse(ranges_text, max_pages)

        # Split the PDF
        self.pdf_splitter.split_file(source_path, page_ranges, output_dir, basename)

    def compress_pdf(
        self, source_path: str, output_path: str, quality: int
    ) -> tuple[bool, str]:
        """
        Compress a PDF file.

        Args:
            source_path: Path to the source PDF file
            output_path: Path where the compressed PDF should be saved
            quality: Compression quality (1-100, higher = better quality, larger file)

        Returns:
            Tuple of (success: bool, message: str)

        Note:
            This method delegates to the PdfCompressor service in the logic layer.
            The actual PDF compression logic is in codes/logic/pdf/services/pdf_compressor.py
        """
        try:
            if not source_path or not Path(source_path).exists():
                return False, "Source file does not exist"

            if not (1 <= quality <= 100):
                return False, "Quality must be between 1 and 100"

            # Get input file size before compression
            source = Path(source_path)
            input_size = source.stat().st_size

            # Perform compression
            self.pdf_compressor.compress(source_path, output_path, quality)

            # Get output file size after compression
            output = Path(output_path)
            if not output.exists():
                return False, "Output file was not created"

            output_size = output.stat().st_size

            # Build success message
            message = f"PDF compressed successfully: {output_path}"

            # Check if sizes are similar (within 5% threshold)
            size_difference = abs(output_size - input_size)
            size_threshold = input_size * 0.05  # 5% of input size

            if size_difference <= size_threshold:
                message += (
                    "\n\nNote: The output file size is similar to the input file size. "
                    "This likely indicates that the PDF compression threshold is already attained."
                )

            return True, message
        except FileNotFoundError as e:
            return False, str(e)
        except ValueError as e:
            return False, str(e)
        except IOError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Compression failed: {str(e)}"
