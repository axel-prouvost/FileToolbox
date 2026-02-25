"""Image File Model - Represents an image file with metadata."""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple
from PIL import Image
from codes.logic.image.model.image_metadata import ImageMetadata


@dataclass
class ImageFile:
    """
    Represents an image file with its properties and metadata.
    
    Attributes:
        path: Path to the image file
        format: Image format (e.g., 'PNG', 'JPEG')
        width: Image width in pixels
        height: Image height in pixels
        metadata: Image metadata including EXIF data
    """
    path: Path
    format: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    metadata: Optional[ImageMetadata] = None

    def load(self) -> Image.Image:
        """
        Load the image from the file path.
        
        Returns:
            PIL Image object
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            IOError: If the file cannot be opened as an image
        """
        img = Image.open(self.path)
        self.format = img.format
        self.width, self.height = img.size
        return img

    def get_dimensions(self) -> Tuple[int, int]:
        """
        Get image dimensions (width, height).
        
        Returns:
            Tuple of (width, height) in pixels
            
        Note:
            If dimensions are not cached, the image will be loaded.
        """
        if self.width is None or self.height is None:
            img = self.load()
            self.width, self.height = img.size
        return self.width, self.height

    def get_metadata(self, reload: bool = False) -> ImageMetadata:
        """
        Get image metadata including EXIF data.
        
        Args:
            reload: If True, reload metadata even if already cached
            
        Returns:
            ImageMetadata object containing EXIF and camera information
        """
        if self.metadata is None or reload:
            self.metadata = ImageMetadata.from_file(self.path)
        return self.metadata

