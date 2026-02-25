"""View module for File Tools application."""

from codes.presentation.view.csv_tab_view import CsvTabView
from codes.presentation.view.excel_tab_view import ExcelTabView
from codes.presentation.view.jpeg_tab_view import JpegTabView
from codes.presentation.view.json_tab_view import JsonTabView
from codes.presentation.view.merge_tab_view import MergeTabView
from codes.presentation.view.pdf_tools_view import PdfToolsView
from codes.presentation.view.png_tab_view import PngTabView
from codes.presentation.view.split_tab_view import SplitTabView

__all__ = [
    "PdfToolsView",
    "MergeTabView",
    "SplitTabView",
    "PngTabView",
    "JpegTabView",
    "CsvTabView",
    "ExcelTabView",
    "JsonTabView",
]

