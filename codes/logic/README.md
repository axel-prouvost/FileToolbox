# Business Logic - File Manager

This directory contains all the business logic of the application, organized by file type.

## Structure

### 📁 `image/`
Image file management (PNG, JPEG, etc.)

### 📁 `pdf/`
PDF file management

## Development Principles

### Object-Oriented Architecture
- Each file type has its own models and services
- Use of abstract classes to define common interfaces
- Implementation of the Strategy pattern for different processing algorithms

### File Organization
- **Models** (`model/`) : Classes representing business entities
- **Services** (`services/`) : Classes containing processing logic

### Naming Conventions
- Classes : PascalCase (e.g., `ImageProcessor`, `PDFMerger`)
- Methods : snake_case (e.g., `process_image`, `merge_pdfs`)
- Files : snake_case (e.g., `image_processor.py`, `pdf_merger.py`)

### Input and Output Types
- **Inputs** : File paths, data objects, configuration parameters
- **Outputs** : Processed files, metadata, operation reports
- **Error handling** : Custom exceptions with explicit messages

## Files to Create Examples (you are free to follow those suggestions, or not !)

### Models (model/)
- `base_file.py` : Abstract base class for all file types
- `file_metadata.py` : Class for storing file metadata
- `processing_result.py` : Class for encapsulating operation results

### Services (services/)
- `file_validator.py` : Input file validation
- `file_processor.py` : Generic file processing
- `error_handler.py` : Centralized error handling

## Inheritance Examples

### File Hierarchy
- **`BaseFile`** (Abstract Base Class)
  - **`ImageFile`** → Inherits from `BaseFile` for image-specific functionality
  - **`PDFFile`** → Inherits from `BaseFile` for PDF-specific functionality

**Key Relationships:**
- `BaseFile` defines common interface: `load()`, `save()`, `get_file_size()`
- `ImageFile` adds image-specific methods: `get_dimensions()`
- `PDFFile` adds PDF-specific methods: `get_page_count()`
- Both specialized classes override abstract methods with their own implementations