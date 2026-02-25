"""Image Metadata Model - Handles EXIF and camera information."""

from pathlib import Path
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field, field_validator, ConfigDict
from PIL import Image, ExifTags


class ImageMetadata(BaseModel):
    """
    Represents image metadata including EXIF data and camera information with validation.
    
    Attributes:
        exif_data: Dictionary containing EXIF tag names and values
        camera_info: Formatted camera make and model string
    """
    exif_data: Dict[str, Any] = Field(default_factory=dict, description="EXIF tag names and values")
    camera_info: Optional[str] = Field(None, description="Camera make and model string")

    @field_validator('camera_info')
    @classmethod
    def validate_camera_info(cls, v: Optional[str]) -> Optional[str]:
        """Validate camera_info format if provided."""
        if v is not None and len(v.strip()) == 0:
            return None
        return v

    @classmethod
    def from_file(cls, path: Path) -> "ImageMetadata":
        """
        Create ImageMetadata from an image file.
        
        Args:
            path: Path to the image file
            
        Returns:
            ImageMetadata instance with extracted EXIF data
            
        Note:
            If EXIF data cannot be read, returns empty metadata.
        """
        exif_dict: Dict[str, Any] = {}
        camera_info: Optional[str] = None
        
        try:
            with Image.open(path) as img:
                raw = img.getexif()
                if raw:
                    for tag_id, value in raw.items():
                        tag_name = ExifTags.TAGS.get(tag_id, tag_id)
                        exif_dict[tag_name] = value

                    make = exif_dict.get("Make")
                    model = exif_dict.get("Model")
                    if make or model:
                        camera_info = f"{make or ''} {model or ''}".strip() or None
        except Exception:
            pass
        
        return cls(exif_data=exif_dict, camera_info=camera_info)

    model_config = ConfigDict(frozen=True)  # Make the model immutable after creation

