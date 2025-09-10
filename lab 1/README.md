# Lab 1: Image Editor

This is a Python GUI application for basic image editing operations using OpenCV and Tkinter. The application provides a user-friendly interface for performing common image manipulation tasks.

## Features

1. **Image Loading**: Load images from your local file system
2. **Resize Functionality**: 
   - Interactive sliders for percentage-based resizing
   - Manual input fields for precise dimension control
3. **Color Channel Extraction**:
   - Extract individual RGB channels (Red, Green, Blue)
   - Extract composite colors (Yellow, Cyan)
4. **Background Removal**: Simple background removal algorithm
5. **Image Cropping**: Interactive drag-to-crop functionality

## Requirements

- Python 3.6 or higher
- OpenCV
- NumPy
- Pillow (PIL)

Note: These requirements are the same as Lab 2. You can install them using the requirements.txt file in the lab2 directory:
```bash
pip install -r ../lab2/requirements.txt
```

## Usage

1. Run the application:
   ```bash
   python image_editor.py
   ```

2. Click "Load Image" to select an image file

3. Use the various tools in the left panel to manipulate the image:
   - Adjust sliders or enter values in the resize fields to change image dimensions
   - Click color extraction buttons to isolate specific color channels
   - Click "Remove Background (Simple)" to attempt background removal
   - Drag on the input image to select a cropping area

4. View the processed image in the output display area

## Implementation Details

The application uses a Tkinter-based GUI with two main panels:
- Left panel: Control interface with settings and tools
- Right panel: Image display area with input and output views

Key components:
- `ImageEditorApp` class: Main application controller
- OpenCV for image processing operations
- PIL/Pillow for image display in Tkinter
- Canvas widgets for interactive image manipulation

## Limitations

- The background removal feature uses a simple algorithm and may not work well with complex images
- Crop functionality requires precise mouse movements for accurate selection
- No save functionality for processed images
