# PDF Models - Data Structures

This directory contains data models and classes representing PDF-related entities.

## Role in Architecture

The **Model Layer** defines data structures and entities used throughout the application:
- Classes representing business entities (PDF files, pages, etc.)
- Data transfer objects (DTOs)
- Value objects
- Domain models



### Why No Models Are Currently Needed

The PDF services (`PdfMerger`, `PdfSplitter`, `PdfCompressor`, `PageRangeParser`) are designed as simple file operations that work directly with file paths and return basic types:

- **`PdfMerger.merge_files()`** → Returns `None` (void operation)
- **`PdfSplitter.split_file()`** → Returns `List[str]` (list of output file paths)
- **`PdfCompressor.compress()`** → Returns `None` (void operation)
- **`PageRangeParser.parse()`** → Returns `List[Tuple[int, int]]` (list of page ranges)

These operations don't require complex data structures because:
1. **Simple Input/Output**: Operations take file paths as strings and return simple types
2. **No Preview Functionality**: Unlike CSV services (which use `CsvPreview` for UI previews), PDF operations don't need preview models
3. **No Structured Metadata**: PDF metadata is accessed directly via `pypdf` when needed, not passed between layers
4. **Direct File Operations**: Services perform file I/O directly without needing intermediate data structures

### When Models Would Be Useful

Models should be created if any of these needs arise:
- **PDF Preview**: If the UI needs to display PDF information (page count, metadata) before processing
- **Structured Metadata**: If PDF metadata needs to be passed between layers in a structured way
- **Validation Objects**: If we need reusable PDF validation logic (e.g., `PdfFile.validate()`)
- **Result Objects**: If operations need to return structured results with status, messages, and error details
- **Page Representation**: If individual pages need to be represented as objects with properties (dimensions, rotation, etc.)

## Planned Models

### PDFFile
Represents a PDF file with metadata.

**Potential Properties:**
- `file_path: str` - Path to the PDF file
- `page_count: int` - Number of pages
- `file_size: int` - File size in bytes
- `metadata: dict` - PDF metadata (author, title, etc.)

**Potential Methods:**
- `get_page_count() -> int`
- `get_metadata() -> dict`
- `validate() -> bool`

### PDFPage
Represents a single page in a PDF.

**Potential Properties:**
- `page_number: int` - Page number (1-based)
- `width: float` - Page width
- `height: float` - Page height
- `rotation: int` - Page rotation angle

### ProcessingResult
Represents the result of a PDF operation.

**Potential Properties:**
- `success: bool` - Whether operation succeeded
- `output_path: str` - Path to output file
- `message: str` - Status message
- `errors: List[str]` - List of errors if any

## Development Principles

### Responsibilities
- ✅ Define data structures
- ✅ Encapsulate business entities
- ✅ Provide data validation methods
- ✅ Represent domain concepts

### What NOT to Do
- ❌ Contain business logic (belongs in services)
- ❌ Handle file I/O directly
- ❌ Know about UI or controllers
- ❌ Perform complex operations

## Model Types

### Entity Models
Represent core business entities (e.g., `PDFFile`, `PDFPage`).

### Value Objects
Immutable objects representing values (e.g., `PageRange`, `FileMetadata`).

### Data Transfer Objects (DTOs)
Simple objects for transferring data between layers (e.g., `ProcessingResult`).

## Best Practices

1. **Immutability**: Prefer immutable models when possible
2. **Validation**: Include validation logic in models
3. **Encapsulation**: Hide internal representation
4. **Documentation**: Document all properties and methods
5. **Type Hints**: Use type hints for all properties and methods



