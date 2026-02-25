"""JPEG Compressor Service - Business logic for compressing JPEG files."""

from pathlib import Path
from PIL import Image, UnidentifiedImageError


class JpegCompressor:
    """Service for compressing JPEG files."""

    def compress(self, source_path: str, output_path: str, quality: int) -> None:
        """
        Compress a JPEG file.

        Args:
            source_path: Path to the source JPEG file
            output_path: Path where the compressed JPEG should be saved
            quality: Compression quality (1-100, higher = better quality)

        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source file is not a valid JPEG or quality is invalid
            IOError: If output file cannot be written
        """
        source_path_obj = Path(source_path)
        if not source_path_obj.exists():
            raise FileNotFoundError(f"Source file does not exist: {source_path}")
        
        if not (1 <= quality <= 100):
            raise ValueError("Quality must be between 1 and 100")
        
        output_path_obj = Path(output_path)
        output_path_obj.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with Image.open(source_path_obj) as img:
                if img.format != 'JPEG':
                    raise ValueError("Source file must be a JPEG image")
                img.save(output_path_obj, 'JPEG', quality=quality)
        except UnidentifiedImageError:
            raise ValueError(f"Source file is not a valid image: {source_path}")
        except ValueError:
            raise
        except (OSError, PermissionError) as exc:
            raise IOError(f"Failed to write output file: {output_path}") from exc
        except Exception as exc:
            raise IOError(f"Failed to compress JPEG: {source_path}") from exc

