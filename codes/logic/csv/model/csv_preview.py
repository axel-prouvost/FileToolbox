"""CSV Preview Models - Data models for CSV and Excel previews."""

from typing import List
from pydantic import BaseModel, Field, field_validator, model_validator, ConfigDict


class CsvPreview(BaseModel):
    """
    Represents a preview of CSV data (first few rows) with validation.
    
    Validates that:
    - num_rows matches the actual number of rows
    - num_columns matches the maximum number of columns in rows
    - separator is a non-empty string (supports custom separators)
    
    Note: The project supports custom separators, so any non-empty string
    is accepted as a separator, not just predefined ones.
    """

    rows: List[List[str]] = Field(..., description="List of CSV rows, each row is a list of strings")
    num_rows: int = Field(..., ge=0, description="Number of rows in the preview")
    num_columns: int = Field(..., ge=0, description="Number of columns (maximum across all rows)")
    separator: str = Field(..., description="CSV separator character")

    @field_validator('separator')
    @classmethod
    def validate_separator(cls, v: str) -> str:
        """
        Validate that separator is a non-empty string.
        
        Note: The project supports custom separators (see CsvReader.get_separator()),
        so we only validate that it's a non-empty string rather than restricting
        to a predefined list. This allows users to specify any separator character.
        """
        if not isinstance(v, str):
            raise ValueError('Separator must be a string')
        if len(v) == 0:
            raise ValueError('Separator cannot be empty')
        # Allow any non-empty string to support custom separators
        # Note: v.strip() would incorrectly reject '\t' (tab), so we check length instead
        return v

    @model_validator(mode='after')
    def validate_consistency(self):
        """Validate that num_rows and num_columns match the actual data."""
        actual_num_rows = len(self.rows)
        if self.num_rows != actual_num_rows:
            raise ValueError(
                f'num_rows ({self.num_rows}) does not match actual rows length ({actual_num_rows})'
            )
        
        if self.rows:
            actual_max_columns = max(len(row) for row in self.rows)
            if self.num_columns != actual_max_columns:
                raise ValueError(
                    f'num_columns ({self.num_columns}) does not match actual max columns ({actual_max_columns})'
                )
        elif self.num_columns != 0:
            raise ValueError('num_columns must be 0 when rows is empty')
        
        return self

    def get_display_rows(self, max_rows: int = 10) -> List[List[str]]:
        """Get rows for display, limited to max_rows."""
        return self.rows[:max_rows]

    model_config = ConfigDict(frozen=True)  # Make the model immutable after creation


class ExcelPreview(BaseModel):
    """
    Represents a preview of Excel data (first few rows after conversion) with validation.
    
    Validates that:
    - num_rows matches the actual number of rows
    - num_columns matches the maximum number of columns in rows
    """

    rows: List[List[str]] = Field(..., description="List of Excel rows, each row is a list of strings")
    num_rows: int = Field(..., ge=0, description="Number of rows in the preview")
    num_columns: int = Field(..., ge=0, description="Number of columns (maximum across all rows)")

    @model_validator(mode='after')
    def validate_consistency(self):
        """Validate that num_rows and num_columns match the actual data."""
        actual_num_rows = len(self.rows)
        if self.num_rows != actual_num_rows:
            raise ValueError(
                f'num_rows ({self.num_rows}) does not match actual rows length ({actual_num_rows})'
            )
        
        if self.rows:
            actual_max_columns = max(len(row) for row in self.rows)
            if self.num_columns != actual_max_columns:
                raise ValueError(
                    f'num_columns ({self.num_columns}) does not match actual max columns ({actual_max_columns})'
                )
        elif self.num_columns != 0:
            raise ValueError('num_columns must be 0 when rows is empty')
        
        return self

    def get_display_rows(self, max_rows: int = 10) -> List[List[str]]:
        """Get rows for display, limited to max_rows."""
        return self.rows[:max_rows]

    model_config = ConfigDict(frozen=True)  # Make the model immutable after creation

