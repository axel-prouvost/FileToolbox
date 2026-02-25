# Image Management

This module handles all aspects related to image file processing (PNG, JPEG, etc.).

## Main Features

- **Format conversion** : Convert between PNG, JPEG, and PDF
- **Image compression** : Compress PNG and JPEG files with quality control

## File Structure

### 📁 `model/`
Classes representing image-related entities.

### 📁 `services/`
Image processing services.

## Current Implementation

### Models (model/)

#### `image_file.py`
Represents an image file with its properties. Contains path, format, dimensions, and metadata. Provides methods to load images and get dimensions.

#### `image_region.py`
Represents an image region for cropping. Contains coordinates (x, y) and dimensions (width, height). Provides methods to validate regions and get area.

#### `image_metadata.py`
Image metadata management including EXIF data. Contains EXIF data, creation date, and camera information. Provides methods to extract and update metadata.

#### `processing_result.py`
Represents the result of an image processing operation. Contains success status, message, and output path.

### Services (services/)

#### `image_converter.py`
Image format conversion service. Provides methods to convert images between PNG, JPEG, and PDF formats.

#### `jpeg_compressor.py`
JPEG compression service. Provides methods to compress JPEG files with quality control.

#### `png_compressor.py`
PNG compression service. Provides methods to compress PNG files with quality control.

## Input and Output Types

### Inputs
- **File paths** : `str` - Path to the image file
- **Quality** : `int` - Quality level (1-100, higher = better quality)

### Outputs
- **Processed files** : Paths to generated files
- **Metadata** : `ImageMetadata` - Image information
- **Operation results** : `ProcessingResult` - Status and details

## Error Handling

All services raise appropriate exceptions:
- `FileNotFoundError`: If source file doesn't exist
- `ValueError`: If source file is not a valid image or quality is invalid
- `IOError`: If output file cannot be written
- `UnidentifiedImageError`: If source file is not a valid image (converted to ValueError)

## External Dependencies

- **Pillow (PIL)** : Basic image manipulation and format conversion
- **reportlab** : PDF generation from images

## Future Enhancements (Optional)

- **Image cropping** : Crop images by coordinates or zones
- **Image resizing** : Modify image dimensions
- **Image merging** : Combine multiple images
- **Advanced metadata processing** : Read and modify EXIF data
- **Batch processing** : Process multiple images at once
