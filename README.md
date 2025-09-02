# ComfyUI Grover Nodes

## Open Path Node 📁

A custom ComfyUI node that provides an easy way to open file and folder paths in your system's default file explorer.

### Features

- **Cross-platform support**: Works on Windows, macOS, and Linux
- **Smart path handling**: Automatically detects whether the path is a file or folder
- **File selection**: On Windows, if you provide a file path, it will open the folder and select the file
- **Simple interface**: Just enter a path and click the "📁 Open Path" button

### Usage

1. Add the "📁 Open Path" node to your workflow
2. Enter a file or folder path in the text input field
3. Click the "📁 Open Path" button to open the location in your system's file explorer

### Supported Path Types

- **Absolute paths**: `C:\Users\YourName\Documents\file.txt` (Windows) or `/home/username/documents/file.txt` (Linux/macOS)
- **Relative paths**: `./outputs/image.png`
- **Folder paths**: Any valid directory path
- **File paths**: Any valid file path

### Platform-Specific Behavior

- **Windows**: Uses `explorer.exe` with `/select` for files to highlight them
- **macOS**: Uses the `open` command
- **Linux**: Uses `xdg-open` with fallbacks to common file managers (nautilus, dolphin, thunar, pcmanfm)

### Error Handling

The node will show error messages if:
- The path doesn't exist
- The path is empty
- The system cannot open the file explorer
- Network errors occur when communicating with the backend

### Installation

1. Clone or download this repository to your ComfyUI custom_nodes directory
2. Restart ComfyUI
3. The node will appear under the "Grover/System" category

### Technical Details

This node consists of:
- **Backend**: Python node that handles the file system operations
- **Frontend**: JavaScript component that provides the button interface
- **API**: HTTP endpoint for communication between frontend and backend
