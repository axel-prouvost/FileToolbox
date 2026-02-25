"""PDF Compressor Service - Business logic for compressing PDF files."""

import io
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DictionaryObject, NameObject, ArrayObject, IndirectObject
from PIL import Image
import tempfile


class PdfCompressor:
    """
    Service for compressing PDF files.
    
    Compresses PDFs by optimizing images, removing unnecessary metadata,
    and applying compression based on quality settings.
    """

    def compress(self, source_path: str, output_path: str, quality: int) -> None:
        """
        Compress a PDF file.

        Args:
            source_path: Path to the source PDF file
            output_path: Path where the compressed PDF should be saved
            quality: Compression quality (1-100, higher = better quality, larger file)
                    1-30: High compression (smaller file, may reduce quality)
                    31-70: Medium compression (balanced)
                    71-100: Low compression (larger file, better quality)

        Raises:
            FileNotFoundError: If source file doesn't exist
            ValueError: If source file is not a valid PDF or quality is invalid
            IOError: If output file cannot be written

        Note:
            Quality affects image compression within the PDF.
            Lower quality values result in smaller file sizes but may reduce image quality.
        """
        source = Path(source_path)

        # 1. Validate source file
        if not source.exists():
            raise FileNotFoundError(f"Source file not found: {source_path}")

        # 2. Validate quality range
        if not (1 <= quality <= 100):
            raise ValueError("Quality must be between 1 and 100")

        try:
            # 3. Read source PDF
            reader = PdfReader(source)
        except Exception as exc:
            raise ValueError(f"Invalid PDF file: {source_path}") from exc

        if not reader.pages:
            raise ValueError("Source PDF contains no pages")

        # 4. Map quality to compression parameters
        # More aggressive compression: quality 10 should give 60-70% reduction,
        # quality 60 should give ~40% reduction
        if quality <= 30:
            # High compression: scale from 0.3 (quality 1) to 0.5 (quality 30)
            # Quality 10: scale ~0.35 (65% reduction), JPEG quality ~30
            image_scale = 0.3 + (quality - 1) * (0.2 / 29)  # Linear: 0.3 at q=1, 0.5 at q=30
            jpeg_quality = max(20, int(20 + (quality - 1) * (20 / 29)))  # 20-40
            compression_level = "high"
        elif quality <= 70:
            # Medium compression: scale from 0.5 (quality 31) to 0.7 (quality 70)
            # Quality 60: scale ~0.6 (40% reduction), JPEG quality ~55
            image_scale = 0.5 + (quality - 31) * (0.2 / 39)  # Linear: 0.5 at q=31, 0.7 at q=70
            jpeg_quality = max(40, int(40 + (quality - 31) * (25 / 39)))  # 40-65
            compression_level = "medium"
        else:
            # Low compression: scale from 0.7 (quality 71) to 0.95 (quality 100)
            image_scale = 0.7 + (quality - 71) * (0.25 / 29)  # Linear: 0.7 at q=71, 0.95 at q=100
            jpeg_quality = max(65, int(65 + (quality - 71) * (25 / 29)))  # 65-90
            compression_level = "low"

        # 5. Create writer and process pages with image compression
        writer = PdfWriter()
        compressed_images = {}  # Cache for compressed images

        # Process each page
        for page_num, page in enumerate(reader.pages):
            # Compress images in the page
            compressed_page = self._compress_page_images(
                page, jpeg_quality, image_scale, compressed_images
            )
            writer.add_page(compressed_page)

        # 6. Apply additional compression based on quality
        if compression_level == "high":
            self._apply_high_compression(writer)
        elif compression_level == "medium":
            self._apply_medium_compression(writer)
        else:
            self._apply_low_compression(writer)

        # 7. Write compressed PDF
        try:
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)

            with output.open("wb") as output_file:
                writer.write(output_file)
        except Exception as exc:
            raise IOError(f"Failed to write output PDF: {output_path}") from exc

    def _compress_page_images(
        self, page, jpeg_quality: int, image_scale: float, compressed_images: dict
    ):
        """
        Compress images in a PDF page by extracting, compressing, and re-embedding them.
        
        Args:
            page: PDF page object
            jpeg_quality: JPEG compression quality (1-100)
            image_scale: Scale factor for images (0.0-1.0)
            compressed_images: Dictionary to cache compressed images
            
        Returns:
            Page with compressed images
        """
        try:
            # Access page resources to find image XObjects
            if '/Resources' in page:
                resources = page['/Resources'].get_object()
                if '/XObject' in resources:
                    xobjects = resources['/XObject'].get_object()
                    
                    for obj_name, xobj_ref in xobjects.items():
                        xobj = xobj_ref.get_object() if hasattr(xobj_ref, 'get_object') else xobj_ref
                        
                        if isinstance(xobj, DictionaryObject) and xobj.get('/Subtype') == '/Image':
                            try:
                                # Use object name as cache key
                                cache_key = f"{obj_name}_{xobj.get('/Width', 0)}_{xobj.get('/Height', 0)}"
                                
                                # Check cache first
                                if cache_key in compressed_images:
                                    compressed_data, new_width, new_height = compressed_images[cache_key]
                                else:
                                    # Extract image data
                                    try:
                                        img_data = xobj.get_data()
                                    except Exception:
                                        # Try alternative method
                                        if hasattr(xobj, '_data'):
                                            img_data = xobj._data
                                        else:
                                            continue
                                    
                                    # Open and compress image
                                    try:
                                        img = Image.open(io.BytesIO(img_data))
                                    except Exception:
                                        # Skip if not a valid image
                                        continue
                                    
                                    # Convert to RGB if necessary
                                    original_size = img.size
                                    if img.mode in ("RGBA", "LA", "P"):
                                        rgb_img = Image.new("RGB", img.size, (255, 255, 255))
                                        if img.mode == "P":
                                            img = img.convert("RGBA")
                                        if img.mode in ("RGBA", "LA"):
                                            alpha = img.split()[-1]
                                            rgb_img.paste(img, mask=alpha)
                                        else:
                                            rgb_img.paste(img)
                                        img = rgb_img
                                    elif img.mode not in ("RGB", "L"):
                                        img = img.convert("RGB")
                                    
                                    # Scale image if needed
                                    if image_scale < 1.0:
                                        new_size = (
                                            int(img.width * image_scale),
                                            int(img.height * image_scale)
                                        )
                                        img = img.resize(new_size, Image.Resampling.LANCZOS)
                                        new_width, new_height = img.size
                                    else:
                                        new_width, new_height = original_size
                                    
                                    # Compress to JPEG
                                    compressed_buffer = io.BytesIO()
                                    img.save(
                                        compressed_buffer,
                                        format='JPEG',
                                        quality=jpeg_quality,
                                        optimize=True
                                    )
                                    compressed_data = compressed_buffer.getvalue()
                                    
                                    # Cache
                                    compressed_images[cache_key] = (compressed_data, new_width, new_height)
                                
                                # Replace the image stream data
                                # Update the stream directly
                                xobj._data = compressed_data
                                
                                # Update filter to JPEG
                                xobj[NameObject('/Filter')] = NameObject('/DCTDecode')
                                
                                # Update color space to RGB
                                xobj[NameObject('/ColorSpace')] = NameObject('/DeviceRGB')
                                
                                # Update width and height
                                xobj[NameObject('/Width')] = new_width
                                xobj[NameObject('/Height')] = new_height
                                
                                # Remove bits per component if present (JPEG handles this)
                                if '/BitsPerComponent' in xobj:
                                    del xobj[NameObject('/BitsPerComponent')]
                                
                            except Exception:
                                # If compression fails, continue with original
                                continue
        except Exception:
            # If page processing fails, return original page
            pass
        
        return page

    def _apply_high_compression(self, writer: PdfWriter) -> None:
        """Apply high compression settings (quality 1-30)."""
        # Remove unnecessary metadata, links, and annotations for maximum compression
        try:
            writer.remove_links()
        except Exception:
            pass  # Links may not exist
        try:
            writer.remove_annotations()
        except Exception:
            pass  # Annotations may not exist

    def _apply_medium_compression(self, writer: PdfWriter) -> None:
        """Apply medium compression settings (quality 31-70)."""
        # Moderate optimization - remove links but preserve annotations
        try:
            writer.remove_links()
        except Exception:
            pass

    def _apply_low_compression(self, writer: PdfWriter) -> None:
        """Apply low compression settings (quality 71-100)."""
        # Minimal optimization, preserve quality and all features
        pass
