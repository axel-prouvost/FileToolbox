# PDF Management

This module handles all aspects related to PDF file processing.

## Main Features

- **PDF splitting** : Extract specific pages
- **PDF merging** : Combine multiple PDFs into one
- **Conversion** : Convert PDF to images

## Optional Feature Ideas

- **Page rotation** : Rotate pages
- **Compression** : Reduce PDF file size
- **Protection** : Add passwords and restrictions
- **Metadata** : Read and modify PDF information

## File Structure

### 📁 `model/`
Classes representing PDF-related entities.

### 📁 `services/`
PDF processing services.

## Files to Create Examples (you are free to follow those suggestions, or not !)

### Models (model/)

#### `pdf_file.py`
Represents a PDF file with its properties. Contains path, page count, metadata, and encryption status. Provides methods to load, save, get page count, and get metadata.

#### `pdf_page.py`
Represents a PDF page. Contains page number, dimensions, and content type. Provides methods to get dimensions, extract text, and get images.

#### `pdf_metadata.py`
PDF metadata management. Contains title, author, subject, creator, and producer. Provides methods to extract and update metadata.

#### `pdf_security.py`
PDF security management. Contains encryption status, permissions, and encryption level. Provides methods to encrypt, decrypt, and set permissions.

### Services (services/)

#### `pdf_processor.py`
Main PDF processing service. Provides methods to process PDFs with various operations, validate PDF files, and get PDF information.

#### `pdf_splitter.py`
PDF splitting service. Provides methods to split PDFs by page ranges, split by bookmarks, and extract single pages.

#### `pdf_merger.py`
PDF merging service. Provides methods to merge PDFs, merge with bookmarks, and insert pages at specific positions.

#### `pdf_converter.py`
PDF conversion service. Provides methods to convert PDFs to images, convert images to PDFs, and extract text from PDFs.

#### `pdf_rotator.py`
PDF page rotation service. Provides methods to rotate individual pages, rotate all pages, and rotate pages by range.

#### `pdf_compressor.py`
PDF compression service. Provides methods to compress PDFs, optimize images within PDFs, and remove duplicate content.

#### `pdf_protector.py`
PDF protection service. Provides methods to add passwords, remove passwords, and set permissions on PDFs.

## Inheritance Examples

### PDF Processors Hierarchy
- **`BasePDFProcessor`** (Abstract Base Class)
  - **`PDFMerger`** → Inherits for PDF merging functionality
  - **`PDFSplitter`** → Inherits for PDF splitting functionality
  - **`PDFConverter`** → Inherits for PDF conversion functionality
  - **`PDFRotator`** → Inherits for PDF rotation functionality
  - **`PDFCompressor`** → Inherits for PDF compression functionality
  - **`PDFProtector`** → Inherits for PDF security functionality

**Key Relationships:**
- `BasePDFProcessor` defines common interface: `process()`, `validate_pdf()`
- Each specialized processor implements `process()` method for its specific operation
- All processors share common PDF validation logic through inheritance

### PDF Pages Hierarchy
- **`BasePage`** (Base Class)
  - **`PDFPage`** → Inherits for PDF page functionality
  - **`ImagePage`** → Inherits for pages converted to images

**Key Relationships:**
- `BasePage` provides common page properties: `page_number`, `dimensions`, `get_area()`
- `PDFPage` adds PDF-specific functionality: `extract_text()`, `get_images()`
- `ImagePage` adds image-specific functionality: `get_image_data()`, `format`
- Both specialized page types extend the base page concept for different use cases

## Input and Output Types

### Inputs
- **PDF file paths** : `str` - Path to the PDF file
- **Page numbers** : `list[int]` - Pages to process
- **Rotation parameters** : `int` - Rotation angle (0, 90, 180, 270)
- **Compression level** : `int` - Compression level (1-9)
- **Passwords** : `str` - For protected PDFs

### Outputs
- **Processed PDF files** : Paths to generated files
- **Extracted images** : `list[str]` - Paths to generated images
- **Metadata** : `PDFMetadata` - PDF information
- **Operation reports** : `ProcessingResult` - Status and details
- **Extracted text** : `str` - PDF text content

## External Dependencies

- **PyPDF2/pypdf** : Basic PDF manipulation
- **ReportLab** : PDF generation
- **Pillow (PIL)** : PDF to image conversion
- **pdf2image** : PDF to image conversion (optional)