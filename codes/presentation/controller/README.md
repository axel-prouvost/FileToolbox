# Controller Layer - Application Controllers

This directory contains controllers that coordinate between the view layer and the business logic layer.

## Role in Architecture

The **Controller Layer** acts as a coordinator/orchestrator that:
- Receives user actions from the view
- Validates and formats input data
- Delegates business operations to logic services
- Handles errors and exceptions
- Updates the view with results or status messages

## Architecture Flow

```
View → Controller → Logic Services
```

The controller layer:
- **Receives** user actions from views
- **Validates** input data before processing
- **Delegates** business logic to services in `codes/logic/`
- **Handles** errors and communicates results back to views
- **Does NOT** contain business logic itself

## Current Implementation

### PDF Tools Controller
- `pdf_tools_controller.py` - Controller for PDF merge and split operations

## Development Principles

### Responsibilities
- ✅ Coordinate between view and logic layers
- ✅ Validate user input
- ✅ Format data for logic services
- ✅ Handle errors and exceptions
- ✅ Update views with results/status
- ✅ Manage service instances (PdfMerger, PdfSplitter, etc.)

### What NOT to Do
- ❌ Implement business logic (belongs in `logic/` layer)
- ❌ Directly manipulate PDF files
- ❌ Perform file I/O operations
- ❌ Contain complex algorithms

## Communication Pattern

### From View to Controller
Views call controller methods with user input data. For example, a view might call `controller.merge_pdfs(file_paths, output_path)` when the user requests a merge operation.

### Controller to Logic Services
Controllers delegate business operations to logic services. For example, a controller might call `self.pdf_merger.merge_files(file_paths, output_path)` to perform the actual merge operation.

## Example Structure

Controllers initialize logic services in their constructor and delegate operations to those services. The controller validates inputs, delegates to the appropriate service, handles errors, and updates the view with results.

## Error Handling

Controllers should:
- Catch exceptions from logic services
- Convert technical errors to user-friendly messages
- Communicate errors back to the view layer
- Log errors for debugging (future implementation)

## Best Practices

1. **Thin Controllers**: Keep controllers thin - they should primarily delegate
2. **No Business Logic**: All business logic belongs in the logic layer
3. **Input Validation**: Validate and sanitize inputs before passing to services
4. **Error Handling**: Always handle errors gracefully
5. **Service Management**: Controllers manage service instances and their lifecycle

