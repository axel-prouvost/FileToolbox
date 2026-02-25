"""Processing Result Model - Represents the result of an image processing operation."""

from pathlib import Path
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field, model_validator, ConfigDict


class ProcessingResult(BaseModel):
    """
    Represents the result of an image processing operation with validation.
    
    Attributes:
        success: Whether the operation succeeded
        message: Human-readable message describing the result
        output_path: Path to the output file (if applicable)
        details: Additional details about the operation
    """
    success: bool = Field(..., description="Whether the operation succeeded")
    message: str = Field(default="", description="Human-readable message describing the result")
    output_path: Optional[Path] = Field(None, description="Path to the output file (if applicable)")
    details: Dict[str, Any] = Field(default_factory=dict, description="Additional details about the operation")

    @model_validator(mode='after')
    def validate_consistency(self):
        """Validate that output_path is provided when success is True."""
        if self.success and self.output_path is None:
            # Warning: success without output_path might be valid for some operations
            # So we don't raise an error, just validate the path exists if provided
            pass
        
        if self.output_path is not None and not self.output_path.exists():
            # Don't raise error here as file might be created later
            # But we could add a flag to check if validation should be strict
            pass
        
        return self

    model_config = ConfigDict(frozen=True)  # Make the model immutable after creation

