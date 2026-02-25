"""Image Tools Controller - Coordinates between view and business logic."""

from pathlib import Path
from typing import Optional

from codes.logic.image.services.png_compressor import PngCompressor
from codes.logic.image.services.jpeg_compressor import JpegCompressor
from codes.logic.image.services.image_converter import ImageConverter


class ImageToolsController:
    """
    Controller for Image Tools operations.

    This controller coordinates between the view layer and the business logic layer.
    It does not contain business logic itself - that belongs in the logic/services layer.
    """

    def __init__(self) -> None:
        """Initialize the controller with required services."""
        self.png_compressor = PngCompressor()
        self.jpeg_compressor = JpegCompressor()
        self.image_converter = ImageConverter()

    def compress_png(
        self, source_path: str, output_path: str, quality: int
    ) -> tuple[bool, str]:
        """
        Compress a PNG file.

        Args:
            source_path: Path to the source PNG file
            output_path: Path where the compressed PNG should be saved
            quality: Compression quality (1-100)

        Returns:
            Tuple of (success: bool, message: str)

        Note:
            This method will delegate to the PngCompressor service in the logic layer.
            The actual compression logic is in codes/logic/image/services/png_compressor.py
        """
        try:
            if not source_path or not Path(source_path).exists():
                return False, "Source file does not exist"
            
            if not (1 <= quality <= 100):
                return False, "Quality must be between 1 and 100"
            
            self.png_compressor.compress(source_path, output_path, quality)
            return True, f"PNG compressed successfully: {output_path}"
        except FileNotFoundError as e:
            return False, str(e)
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Compression failed: {str(e)}"

    def convert_to_jpeg(
        self, source_path: str, output_path: str, quality: int = 90
    ) -> tuple[bool, str]:
        """
        Convert an image file to JPEG format.

        Args:
            source_path: Path to the source image file
            output_path: Path where the JPEG file should be saved
            quality: JPEG quality (1-100), defaults to 90

        Returns:
            Tuple of (success: bool, message: str)

        Note:
            This method will delegate to the ImageConverter service in the logic layer.
            The actual conversion logic is in codes/logic/image/services/image_converter.py
        """
        try:
            if not source_path or not Path(source_path).exists():
                return False, "Source file does not exist"
            
            if not (1 <= quality <= 100):
                return False, "Quality must be between 1 and 100"
            
            self.image_converter.convert_to_jpeg(source_path, output_path, quality)
            return True, f"Image converted to JPEG successfully: {output_path}"
        except FileNotFoundError as e:
            return False, str(e)
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Conversion failed: {str(e)}"

    def convert_to_pdf(self, source_path: str, output_path: str) -> tuple[bool, str]:
        """
        Convert an image file to PDF format.

        Args:
            source_path: Path to the source image file (PNG or JPEG)
            output_path: Path where the PDF file should be saved

        Returns:
            Tuple of (success: bool, message: str)

        Note:
            This method will delegate to the ImageConverter service in the logic layer.
            The actual conversion logic is in codes/logic/image/services/image_converter.py
        """
        try:
            if not source_path or not Path(source_path).exists():
                return False, "Source file does not exist"
            
            self.image_converter.convert_to_pdf(source_path, output_path)
            return True, f"Image converted to PDF successfully: {output_path}"
        except FileNotFoundError as e:
            return False, str(e)
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Conversion failed: {str(e)}"

    def compress_jpeg(
        self, source_path: str, output_path: str, quality: int
    ) -> tuple[bool, str]:
        """
        Compress a JPEG file.

        Args:
            source_path: Path to the source JPEG file
            output_path: Path where the compressed JPEG should be saved
            quality: Compression quality (1-100)

        Returns:
            Tuple of (success: bool, message: str)

        Note:
            This method will delegate to the JpegCompressor service in the logic layer.
            The actual compression logic is in codes/logic/image/services/jpeg_compressor.py
        """
        try:
            if not source_path or not Path(source_path).exists():
                return False, "Source file does not exist"
            
            if not (1 <= quality <= 100):
                return False, "Quality must be between 1 and 100"
            
            self.jpeg_compressor.compress(source_path, output_path, quality)
            return True, f"JPEG compressed successfully: {output_path}"
        except FileNotFoundError as e:
            return False, str(e)
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Compression failed: {str(e)}"

    def convert_to_png(self, source_path: str, output_path: str) -> tuple[bool, str]:
        """
        Convert an image file to PNG format.

        Args:
            source_path: Path to the source image file (JPEG)
            output_path: Path where the PNG file should be saved

        Returns:
            Tuple of (success: bool, message: str)

        Note:
            This method will delegate to the ImageConverter service in the logic layer.
            The actual conversion logic is in codes/logic/image/services/image_converter.py
        """
        try:
            if not source_path or not Path(source_path).exists():
                return False, "Source file does not exist"
            
            self.image_converter.convert_to_png(source_path, output_path)
            return True, f"Image converted to PNG successfully: {output_path}"
        except FileNotFoundError as e:
            return False, str(e)
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Conversion failed: {str(e)}"

