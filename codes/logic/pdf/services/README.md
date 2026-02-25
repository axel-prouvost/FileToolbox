# PDF Services - Business Logic Layer

This directory contains business logic services for PDF operations.

## Role in Architecture

The **Services Layer** contains all business logic for PDF operations:
- PDF file manipulation (merge, split, etc.)
- Data processing and transformation
- Validation of business rules
- File I/O operations

## Architecture Flow

```
View → Controller → Logic Services
```

The services layer:
- **Receives** requests from controllers
- **Implements** business logic and algorithms
- **Performs** file operations and data processing
- **Returns** results or raises exceptions
- **Does NOT** know about the UI or user interface

## Current Implementation

### PDF Operations Services
- `pdf_merger.py` - Service for merging multiple PDF files
- `pdf_splitter.py` - Service for splitting PDF files by page ranges
- `pdf_compressor.py` - Service for compressing PDF files
- `page_range_parser.py` - Service for parsing page range strings

## Development Principles

### Responsibilities
- ✅ Implement business logic and algorithms
- ✅ Perform file operations (read, write, manipulate PDFs)
- ✅ Validate business rules (file formats, page ranges, etc.)
- ✅ Process and transform data
- ✅ Handle technical errors and raise appropriate exceptions

### What NOT to Do
- ❌ Handle user interface concerns
- ❌ Display messages or dialogs
- ❌ Know about views or controllers
- ❌ Make decisions about UI flow

## Service Classes

### PdfMerger
Merges multiple PDF files into a single PDF.

**Responsibilities:**
- Validate input PDF files
- Read pages from each PDF
- Combine pages in order
- Write merged PDF to output path

### PdfSplitter
Splits a PDF file into multiple files based on page ranges.

**Responsibilities:**
- Validate source PDF file
- Extract pages according to ranges
- Create separate PDF files for each range
- Return list of created file paths

### PdfCompressor
Compresses PDF files by optimizing images and applying compression based on quality settings.

**Responsibilities:**
- Validate source PDF file
- Compress images within the PDF
- Apply compression based on quality level (1-100)
- Write compressed PDF to output path

### PageRangeParser
Parses page range strings into structured data.

**Responsibilities:**
- Parse range strings (e.g., "1-3,5,7-")
- Convert 1-based page numbers to 0-based indices
- Validate ranges are within bounds
- Return list of (start, end) tuples

## Error Handling

Services should:
- Raise specific exceptions for different error types
- Use descriptive error messages
- Validate inputs before processing
- Handle file I/O errors appropriately

**Common Exceptions:**
- `FileNotFoundError` - When input files don't exist
- `ValueError` - When input data is invalid
- `IOError` - When file operations fail

## Dependencies

Services may use:
- PDF libraries (PyPDF2, pypdf) for PDF manipulation
- Standard library modules (os, pathlib) for file operations
- Custom models from `../model/` for data structures

## Testing

Services should be:
- **Unit testable** - Can be tested independently
- **Stateless** - No hidden state between calls
- **Pure functions** - Same input produces same output
- **Isolated** - Don't depend on UI or controllers

## Best Practices

1. **Single Responsibility**: Each service class has one clear purpose
2. **Stateless**: Services should be stateless when possible
3. **Error Handling**: Always validate inputs and handle errors
4. **Documentation**: Document method signatures and exceptions
5. **Testability**: Write services to be easily testable

