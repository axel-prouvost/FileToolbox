"""Image Region Model - Represents a rectangular region in an image."""

from dataclasses import dataclass
from typing import Tuple


@dataclass
class ImageRegion:
    """
    Represents a rectangular region within an image.
    
    Attributes:
        x: X coordinate of the top-left corner
        y: Y coordinate of the top-left corner
        width: Width of the region
        height: Height of the region
    """
    x: int
    y: int
    width: int
    height: int

    def is_valid(self, image_size: Tuple[int, int]) -> bool:
        """
        Check if the region is valid for the given image size.
        
        Args:
            image_size: Tuple of (width, height) of the image
            
        Returns:
            True if the region is within image bounds and has positive dimensions
        """
        w, h = image_size
        return (
            self.width > 0 and self.height > 0
            and 0 <= self.x < w
            and 0 <= self.y < h
            and self.x + self.width <= w
            and self.y + self.height <= h
        )

    def as_box(self) -> Tuple[int, int, int, int]:
        """
        Convert region to PIL crop box format (left, top, right, bottom).
        
        Returns:
            Tuple of (left, top, right, bottom) coordinates
        """
        return (self.x, self.y, self.x + self.width, self.y + self.height)

