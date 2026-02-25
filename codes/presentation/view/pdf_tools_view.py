"""File Tools View - Main view container for PDF and image operations."""

import tkinter as tk
from tkinter import ttk
from typing import Optional

from codes.presentation.controller.csv_tools_controller import CsvToolsController
from codes.presentation.controller.image_tools_controller import ImageToolsController
from codes.presentation.controller.pdf_tools_controller import PdfToolsController
from codes.presentation.view.csv_tab_view import CsvTabView
from codes.presentation.view.excel_tab_view import ExcelTabView
from codes.presentation.view.json_tab_view import JsonTabView
from codes.presentation.view.compress_tab_view import CompressTabView
from codes.presentation.view.jpeg_tab_view import JpegTabView
from codes.presentation.view.merge_tab_view import MergeTabView
from codes.presentation.view.png_tab_view import PngTabView
from codes.presentation.view.split_tab_view import SplitTabView


class PdfToolsView(ttk.Frame):
    """Main view for File Tools application with PDF and image operation tabs."""

    def __init__(
        self,
        master: tk.Tk,
        pdf_controller: Optional[PdfToolsController] = None,
        image_controller: Optional[ImageToolsController] = None,
        csv_controller: Optional[CsvToolsController] = None,
    ) -> None:
        """
        Initialize the File Tools view.

        Args:
            master: The root Tk window
            pdf_controller: Optional PDF controller instance. If None, creates a new one.
            image_controller: Optional image controller instance. If None, creates a new one.
            csv_controller: Optional CSV controller instance. If None, creates a new one.
        """
        super().__init__(master)
        self.master = master
        self.pdf_controller = pdf_controller or PdfToolsController()
        self.image_controller = image_controller or ImageToolsController()
        self.csv_controller = csv_controller or CsvToolsController()

        # Configure window
        master.title("File Tools - PDF, Image & Structured Files Operations")
        master.geometry("1000x700")
        master.minsize(900, 600)

        self.pack(fill=tk.BOTH, expand=True)

        # Create main notebook for PDF and Images groups
        self.main_notebook = ttk.Notebook(self)
        self.main_notebook.pack(fill=tk.BOTH, expand=True)

        # PDF Group Tab
        pdf_group_frame = ttk.Frame(self.main_notebook)
        self.main_notebook.add(pdf_group_frame, text="PDF")
        self._build_pdf_group(pdf_group_frame)

        # Images Group Tab
        images_group_frame = ttk.Frame(self.main_notebook)
        self.main_notebook.add(images_group_frame, text="Images")
        self._build_images_group(images_group_frame)

        # Structured Files Group Tab
        structured_files_group_frame = ttk.Frame(self.main_notebook)
        self.main_notebook.add(structured_files_group_frame, text="Structured files")
        self._build_structured_files_group(structured_files_group_frame)

    def _build_pdf_group(self, parent: ttk.Frame) -> None:
        """Build the PDF group with nested tabs."""
        pdf_notebook = ttk.Notebook(parent)
        pdf_notebook.pack(fill=tk.BOTH, expand=True)

        # Merge PDFs Tab
        merge_tab = MergeTabView(pdf_notebook, self.pdf_controller)
        pdf_notebook.add(merge_tab, text="Merge PDFs")

        # Split PDF Tab
        split_tab = SplitTabView(pdf_notebook, self.pdf_controller)
        pdf_notebook.add(split_tab, text="Split PDF")

        # Compress PDF Tab
        compress_tab = CompressTabView(pdf_notebook, self.pdf_controller)
        pdf_notebook.add(compress_tab, text="Compress PDF")

    def _build_images_group(self, parent: ttk.Frame) -> None:
        """Build the Images group with nested tabs."""
        images_notebook = ttk.Notebook(parent)
        images_notebook.pack(fill=tk.BOTH, expand=True)

        # PNG Tab
        png_tab = PngTabView(images_notebook, self.image_controller)
        images_notebook.add(png_tab, text="PNG")

        # JPEG Tab
        jpeg_tab = JpegTabView(images_notebook, self.image_controller)
        images_notebook.add(jpeg_tab, text="JPEG")

    def _build_structured_files_group(self, parent: ttk.Frame) -> None:
        """Build the Structured files group with nested tabs."""
        structured_files_notebook = ttk.Notebook(parent)
        structured_files_notebook.pack(fill=tk.BOTH, expand=True)

        # CSV Tab - all features that take CSV as input
        csv_tab = CsvTabView(structured_files_notebook, self.csv_controller)
        structured_files_notebook.add(csv_tab, text="CSV")

        # Excel Tab - all features that take Excel as input
        excel_tab = ExcelTabView(structured_files_notebook, self.csv_controller)
        structured_files_notebook.add(excel_tab, text="Excel")

        # JSON Tab - all features that take JSON as input
        json_tab = JsonTabView(structured_files_notebook, self.csv_controller)
        structured_files_notebook.add(json_tab, text="JSON")
