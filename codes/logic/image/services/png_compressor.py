"""PNG Compressor Service - Business logic for compressing PNG files."""

from pathlib import Path
from PIL import Image, UnidentifiedImageError


class PngCompressor:
    """Service for compressing PNG files."""

    def compress(self, source_path: str, output_path: str, quality: int) -> None:
        """
        Compress a PNG file.

        Args:
            source_path: Path to the source PNG file
            output_path: Path where the compressed PNG should be saved
            quality: Compression quality (1-100, higher = better quality)

        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source file is not a valid PNG or quality is invalid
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
                if img.format != 'PNG':
                    raise ValueError("Source file must be a PNG image")
                
                # For PNG compression, use optimize for quality < 100
                # For very low quality, reduce colors
                optimize = quality < 100
                
                if quality < 50:
                    # Reduce colors for aggressive compression
                    colors = max(2, int(256 * (quality / 50)))
                    img = img.convert('P', palette=Image.ADAPTIVE, colors=colors)
                
                img.save(output_path_obj, 'PNG', optimize=optimize)
        except UnidentifiedImageError:
            raise ValueError(f"Source file is not a valid image: {source_path}")
        except ValueError:
            raise
        except (OSError, PermissionError) as exc:
            raise IOError(f"Failed to write output file: {output_path}") from exc
        except Exception as exc:
            raise IOError(f"Failed to compress PNG: {source_path}") from exc

