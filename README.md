# File Manager for PDF and Images

![Project status](https://img.shields.io/badge/status-alpha-orange)
![License](https://img.shields.io/badge/license-non--commercial-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20desktop-0078D6)
![Python](https://img.shields.io/badge/python-3.8%2B-3776AB)

A SIMPLE desktop tool to LOCALLY manage, cut, merge and convert PDF files, images (PNG/JPEG) and structured data (CSV/Excel/JSON). 

## Features

- **PDF tools**
  - Merge multiple PDF files, reorder them, and export a single output file.
  - Split (cut) PDF documents into smaller files.

- **Image tools**
  - Convert images between PNG and JPEG.
  - Perform basic operations such as cropping or combining images.

- **Structured data tools (CSV / Excel / JSON)**
  - Load CSV files and preview the first rows to quickly validate the structure (columns, dates, coordinates, etc.).
  - Export the source data to CSV (with a different separator), Excel or JSON.

- **Desktop experience**
  - Classic Windows desktop interface with tabs for each family of tools.
  - Works fully offline on your machine.

## Screenshots

PDF merge tab:

![Merge PDFs tab](images/pdf_merger.png)

CSV preview and conversion tab:

![CSV handler tab](images/csv_handler.png)

## Getting started (end users)

### Option 1 – Windows executable (recommended)

1. Download or build the application, then locate `dist/FileToolbox.exe`.
2. Double-click `FileToolbox.exe` to launch the desktop application.
3. If Windows SmartScreen displays a warning, confirm that you trust the application to continue.

### Option 2 – Run from source (advanced users)

1. Install Python and set up the project as described in the **Installation and Setup** section below.
2. Run the application with:
   ```bash
   python -m codes
   ```

### Typical workflows

- **Merge PDFs**
  - Open the **PDF** tab, choose **Merge PDFs**.
  - Add your PDF files, reorder them if needed, choose an output folder, then click **Merge**.

- **Preview and convert CSV data**
  - Open the **Structured files → CSV** tab.
  - Load your CSV file to preview the first rows and check that columns are correctly parsed.
  - Choose the target format (CSV with another separator, Excel, or JSON) and export.

- **Compress or convert images**
  - Open the **Images** tab (PNG/JPEG).
  - Load one or several images, choose the desired operation (compression or format conversion), then export the result.

## Project Structure

### 📁 `codes/`
Main directory containing all application source code.

#### `codes/__main__.py`
Main entry point of the application. This is where the application starts.

#### `codes/data/`
Directory for storing data files, examples, and resources used by the application.

#### `codes/logic/`
Contains all business logic of the application, organized by file type.

##### `codes/logic/image/`
Image file management (PNG, JPEG).

##### `codes/logic/pdf/`
PDF file management.

#### `codes/presentation/`
User interface and application controllers.

##### `codes/presentation/controller/`
Controllers that manage interactions between the interface and business logic.

##### `codes/presentation/view/`
Views and user interfaces.

### 📄 `pyproject.toml`
Python project configuration file containing dependencies and metadata.

### 📄 `LICENSE.md`
Project usage license.

## Installation and Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Creating the Virtual Environment

1. **Create the virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -e .
   ```

### Starting the Application

```bash
python -m codes
```

### Windows executable

If you just want to use the app without installing Python, a packaged Windows executable is available:

- **Path**: `FileToolbox.exe`
- **Usage**: double-click `FileToolbox.exe` to launch the desktop application.
- **Note**: depending on your Windows SmartScreen settings, you may have to confirm that you trust the application the first time you run it.

## Contribution

This project is developed collaboratively. Each developer must:

1. Create a branch for their modifications
2. Follow the defined file structure
3. Add tests for new features
4. Document code according to Python standards

### Contribution Workflow

#### Create a Branch for Your Modifications
```bash
# Create and switch to a new branch
git checkout -b feature/your-feature-name

# Or for a bug fix
git checkout -b fix/bug-description
```

#### Make a Merge Request (Pull Request)
1. **Push your branch:**
   ```bash
   git add .
   git commit -m "Description of your changes"
   git push origin feature/your-feature-name
   ```

2. **Create a Pull Request:**
   - Go to GitHub/GitLab
   - Click on "New Pull Request" or "Merge Request"
   - Select your branch as source
   - Describe your changes
   - Assign reviewers if necessary

3. **Wait for review** and fix if necessary

#### Add a New Library

1. **Modify the `pyproject.toml` file:**
   ```toml
   dependencies = [
       "Pillow>=10.0.0",
       "PyPDF2>=3.0.0",
       "your-new-library>=1.0.0",  # Add here
   ]
   ```

2. **Reload the virtual environment:**
   ```bash
   # Deactivate current environment
   deactivate
   
   # Reactivate the environment
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   
   # Install new dependencies
   pip install -e .
   ```

3. **Test that everything works:** (won't work now since I did not start the UI)
   ```bash
   python -m codes
   ```

## License

This project is under a non-commercial license. See `LICENSE.md` for more details.