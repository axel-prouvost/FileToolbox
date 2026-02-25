# User Interface - File Manager

This directory contains all user interface logic and application controllers.

## Structure

### 📁 `controller/`
Controllers that manage interactions between the interface and business logic.

### 📁 `view/`
Views and user interfaces (GUI, CLI, API).

## Development Principles

### MVC Architecture
- **Model** : Business logic in `../logic/`
- **View** : User interface in `view/`
- **Controller** : Orchestration in `controller/`

### Separation of Concerns
- Controllers orchestrate operations
- Views handle display and interactions
- Business logic remains in `logic/` modules

## Files to Create Examples

### Controllers (controller/)

#### `main_controller.py`
Main application controller. Provides methods to initialize the application, handle file selection, and coordinate operations.

#### `image_controller.py`
Controller for image operations. Provides methods to process image operations, validate image inputs, and handle image conversion.

#### `pdf_controller.py`
Controller for PDF operations. Provides methods to process PDF operations, validate PDF inputs, and handle PDF merging.

#### `file_controller.py`
Controller for file management. Provides methods to select files, validate file paths, and handle batch operations.

### Views (view/)

#### `main_window.py`
Main application window. Provides methods to set up the UI, connect signals, and update status messages.

#### `image_view.py`
Interface for image operations. Provides methods to display image previews, show crop interface, and update conversion options.

#### `pdf_view.py`
Interface for PDF operations. Provides methods to display PDF previews, show page selector, and update merge options.

#### `file_dialog.py`
File selection dialog. Provides methods to select files, select output directories, and show save dialogs.

#### `progress_dialog.py`
Operation progress dialog. Provides methods to show progress, update progress percentage, and show completion messages.

## Input and Output Types

### User Inputs
- **File selection** : Paths to files to process
- **Operation parameters** : Options and configurations
- **Commands** : Actions requested by the user

### Interface Outputs
- **Previews** : File previews
- **Status messages** : Information about operation status
- **Results** : Generated files and reports
- **Errors** : Explicit error messages

## Recommended Technologies

### Graphical Interface
- **Tkinter** : Native Python interface (recommended for beginners)
- **PyQt/PySide** : More advanced interface
- **Kivy** : Modern and responsive interface

### Command Line Interface
- **argparse** : Command line argument management
- **click** : Modern CLI framework
- **rich** : Colored and formatted display

### API Interface
- **Flask** : Simple web API
- **FastAPI** : Modern and performant API