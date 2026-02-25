"""Image Processing Module - Models and services for image manipulation."""

# Import models for backward compatibility
from codes.logic.image.model import (
    ImageRegion,
    ImageMetadata,
    ImageFile,
    ProcessingResult,
)

# Import service classes
from codes.logic.image.services.image_converter import ImageConverter
from codes.logic.image.services.jpeg_compressor import JpegCompressor
from codes.logic.image.services.png_compressor import PngCompressor

__all__ = [
    # Models
    "ImageRegion",
    "ImageMetadata",
    "ImageFile",
    "ProcessingResult",
    # Services
    "ImageConverter",
    "JpegCompressor",
    "PngCompressor",
]
