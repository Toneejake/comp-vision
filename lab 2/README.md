# Image Filter Application

This is a Python application that performs edge detection and various image filtering operations using OpenCV. The application features an improved graphical user interface that allows users to upload an image and view different filtering results in organized sections.

## Features

1. **Identity Filter**: Displays the original image unchanged
2. **Blur Filters**:
   - Box Blur
   - Gaussian Blur
   - Median Blur
3. **Sharpening Filters**:
   - Emboss Filter
4. **Edge Detection**:
   - Sobel Edge Detection
   - Canny Edge Detection
   - Gaussian-based Edge Detection

## Improved UI

The application now features:
- Organized sections with clear labeling
- Scrollable interface for better viewing
- Consistent layout for all filter results
- Responsive design that adapts to different screen sizes

## Requirements

- Python 3.6 or higher
- OpenCV
- NumPy
- Pillow

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python main.py
   ```
2. Click the "Upload Image" button to select an image file
3. View the different filter results in their respective organized sections
4. Scroll vertically to see all filter results

## Project Structure

- `main.py`: Contains the GUI implementation using tkinter
- `image_processor.py`: Contains all image processing functions using OpenCV
- `requirements.txt`: Lists all required Python packages

## Image Processing Functions

All image processing is performed using OpenCV functions:
- `cv2.blur()`: For box blur
- `cv2.GaussianBlur()`: For Gaussian blur
- `cv2.medianBlur()`: For median blur
- `cv2.filter2D()`: For custom kernel operations (emboss)
- `cv2.Sobel()`: For Sobel edge detection
- `cv2.Canny()`: For Canny edge detection
- `cv2.Laplacian()`: For Gaussian-based edge detection

## Supported Image Formats

The application supports common image formats including:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- TIFF (.tiff)
