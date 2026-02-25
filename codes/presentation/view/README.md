# View Layer - User Interface Components

This directory contains all user interface (UI) components for the application.

## Role in Architecture

The **View Layer** is responsible for:
- Displaying the user interface (GUI components)
- Handling user interactions (button clicks, input fields, etc.)
- Presenting data to the user
- Collecting user input

## Architecture Flow

```
View → Controller → Logic Services
```

The view layer:
- **Receives** user input and events
- **Sends** user actions to the controller
- **Displays** information received from the controller
- **Does NOT** contain business logic

## Current Implementation

### Main View
- `pdf_tools_view.py` - Main application window with tabs

### Tab Views
- `merge_tab_view.py` - UI for PDF merging operations
- `split_tab_view.py` - UI for PDF splitting operations

### Helper Classes
- `merge_listbox_handler.py` - Helper for managing listbox operations in merge tab

## Development Principles

### Responsibilities
- ✅ Create and manage UI widgets (buttons, labels, entries, etc.)
- ✅ Handle UI layout and styling
- ✅ Collect user input from form fields
- ✅ Display messages and feedback to users
- ✅ Delegate business operations to the controller

### What NOT to Do
- ❌ Implement business logic (belongs in `logic/` layer)
- ❌ Directly manipulate files or data
- ❌ Perform PDF operations
- ❌ Make decisions about data processing

## Communication with Controller

Views communicate with controllers by:
1. Calling controller methods when user actions occur
2. Passing user input data to controller methods
3. Receiving results/status from controller (future implementation)

### Example Flow

Views collect user input from UI components and delegate operations to the controller. For example, in a merge tab view, the view collects file paths and output path from the UI, then calls the controller's merge method to perform the operation.

## File Organization

- **Main views**: Complete UI windows or major components
- **Tab views**: Individual tab interfaces
- **Helper classes**: Reusable UI components or handlers

## Technology

This project uses **Tkinter** (`tkinter` and `ttk`) for the graphical user interface.

