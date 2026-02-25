"""Image Converter Service - Business logic for converting images."""

from pathlib import Path
from PIL import Image, UnidentifiedImageError
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


class ImageConverter:
    """
    Service for converting images between formats.

    This is a stub service. The actual conversion logic will be implemented later.
    """

    def convert_to_jpeg(
        self, source_path: str, output_path: str, quality: int
    ) -> None:
        """
        Convert an image file to JPEG format.

        Args:
            source_path: Path to the source image file
            output_path: Path where the JPEG file should be saved
            quality: JPEG quality (1-100, higher = better quality)

        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source file is not a valid image or quality is invalid
            IOError: If output file cannot be written

        Note:
            This is a stub method. Backend functionality will be implemented later.
        """
        # TODO: Implement PNG to JPEG conversion logic
        # Expected implementation:
        # 1. Validate source file exists and is a valid image
        # 2. Load image
        # 3. Convert to RGB if necessary (PNG may have alpha channel)
        # 4. Save as JPEG with specified quality
        source_path_obj = Path(source_path)
        if not source_path_obj.exists():
            raise FileNotFoundError(f"Source file does not exist: {source_path}")
        
        if not (1 <= quality <= 100):
            raise ValueError("Quality must be between 1 and 100")
        
        output_path_obj = Path(output_path)
        output_path_obj.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with Image.open(source_path_obj) as img:
                # Convert to RGB if necessary (remove alpha channel for JPEG)
                # JPEG doesn't support transparency, so convert RGBA/LA/P to RGB
                if img.mode in ("RGBA", "LA", "P"):
                    img = img.convert("RGB")
                elif img.mode not in ("RGB", "L"):
                    img = img.convert("RGB")
                
                img.save(output_path_obj, 'JPEG', quality=quality)
        except UnidentifiedImageError:
            raise ValueError(f"Source file is not a valid image: {source_path}")
        except (OSError, PermissionError) as exc:
            raise IOError(f"Failed to write output file: {output_path}") from exc
        except Exception as exc:
            raise IOError(f"Failed to convert image: {source_path}") from exc

    def convert_to_pdf(self, source_path: str, output_path: str) -> None:
        """
        Convert an image file to PDF format.

        Args:
            source_path: Path to the source image file (PNG or JPEG)
            output_path: Path where the PDF file should be saved

        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source file is not a valid image
            IOError: If output file cannot be written

        Note:
            This is a stub method. Backend functionality will be implemented later.
        """
        # TODO: Implement image to PDF conversion logic
        # Expected implementation:
        # 1. Validate source file exists and is a valid image
        # 2. Load image and get dimensions
        # 3. Create PDF with image embedded
        # 4. Save PDF to output_path
        source_path_obj = Path(source_path)
        if not source_path_obj.exists():
            raise FileNotFoundError(f"Source file does not exist: {source_path}")
        
        output_path_obj = Path(output_path)
        output_path_obj.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with Image.open(source_path_obj) as img:
                width, height = img.size
                # Use the already-opened image instead of opening it again
                c = canvas.Canvas(str(output_path_obj), pagesize=(width, height))
                # Create ImageReader from the image object
                img_reader = ImageReader(img)
                c.drawImage(img_reader, 0, 0, width=width, height=height)
                c.save()
        except UnidentifiedImageError:
            raise ValueError(f"Source file is not a valid image: {source_path}")
        except (OSError, PermissionError) as exc:
            raise IOError(f"Failed to write output file: {output_path}") from exc
        except Exception as exc:
            raise IOError(f"Failed to convert image to PDF: {source_path}") from exc

    def convert_to_png(self, source_path: str, output_path: str) -> None:
        """
        Convert an image file to PNG format.

        Args:
            source_path: Path to the source image file (JPEG)
            output_path: Path where the PNG file should be saved

        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source file is not a valid image
            IOError: If output file cannot be written

        Note:
            This is a stub method. Backend functionality will be implemented later.
        """
        # TODO: Implement JPEG to PNG conversion logic
        # Expected implementation:
        # 1. Validate source file exists and is a valid image
        # 2. Load image
        # 3. Convert to PNG format
        # 4. Save PNG to output_path
        source_path_obj = Path(source_path)
        if not source_path_obj.exists():
            raise FileNotFoundError(f"Source file does not exist: {source_path}")
        
        output_path_obj = Path(output_path)
        output_path_obj.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with Image.open(source_path_obj) as img:
                img.save(output_path_obj, 'PNG')
        except UnidentifiedImageError:
            raise ValueError(f"Source file is not a valid image: {source_path}")
        except (OSError, PermissionError) as exc:
            raise IOError(f"Failed to write output file: {output_path}") from exc
        except Exception as exc:
            raise IOError(f"Failed to convert image: {source_path}") from exc

