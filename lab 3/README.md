# Lab 3: Histogram Equalization and Contrast Adjustment

This is a Python GUI application that demonstrates histogram equalization and contrast adjustment techniques in computer vision. The application allows users to load images and apply different histogram-based enhancement methods to improve image contrast.

## Features

1. **Image Loading**: Load images from your local file system
2. **Global Histogram Equalization**: Apply standard histogram equalization to enhance overall contrast
3. **CLAHE (Contrast Limited Adaptive Histogram Equalization)**: Apply adaptive histogram equalization for localized contrast enhancement
4. **Visual Comparison**: View original, equalized, and CLAHE-processed images side-by-side
5. **Histogram Visualization**: Display histograms for all image versions to analyze pixel distribution

## Requirements

- Python 3.6 or higher
- OpenCV
- NumPy
- Matplotlib
- Pillow (PIL)

Note: These requirements are similar to the previous labs. You can install them using:
```bash
pip install opencv-python numpy matplotlib Pillow
```

## Usage

1. Run the application:
   ```bash
   python histogram_equalization.py
   ```

2. Click "Load Image" to select an image file

3. Click "Process Image" to apply histogram equalization techniques

4. View the results in the image display area:
   - Original Image: The unprocessed input image
   - Equalized Image: Image after global histogram equalization
   - CLAHE Image: Image after Contrast Limited Adaptive Histogram Equalization

5. Examine the histograms below to understand how pixel distributions change with each technique

## Implementation Details

The application uses a Tkinter-based GUI with a structured layout:

### Main Components:
- `HistogramEqualizationApp` class: Main application controller
- OpenCV for image processing operations
- PIL/Pillow for image display in Tkinter
- Matplotlib for histogram visualization

### Key Functions:
- `load_image()`: Loads and converts images to grayscale
- `process_image()`: Applies histogram equalization techniques
- `display_image()`: Shows images in the GUI
- `display_histogram()`: Visualizes pixel distribution histograms

## Theory

### Histogram Equalization
Histogram equalization is a technique used to improve contrast in images by redistributing pixel intensity values over the entire range. It enables better visibility of details in images with poor contrast.

### CLAHE (Contrast Limited Adaptive Histogram Equalization)
CLAHE is an advanced form of histogram equalization that operates on small regions (tiles) of the image rather than the entire image. This approach helps prevent over-amplification of noise while enhancing local contrast.

## Answers to Lab Questions

### What is histogram equalization?
Histogram equalization is a technique in image processing that improves contrast by redistributing pixel intensity values over the entire range, making details more visible in images with poor contrast.

### Why do we need histogram equalization?
We need histogram equalization to enhance image contrast, especially in images where the pixel intensities are concentrated in a narrow range, making details hard to distinguish.

### How does histogram equalization work?
Histogram equalization works by calculating the cumulative distribution function (CDF) of the image histogram and using it to remap pixel values, spreading them across the full intensity range.

### How does CLAHE work?
CLAHE works by dividing the image into small regions (tiles), applying histogram equalization to each tile independently, and then combining the results while limiting contrast enhancement to prevent noise amplification.

### What is the possible real-world application for histogram equalization?
Real-world applications include medical imaging enhancement, satellite/aerial imagery processing, surveillance camera footage improvement, and general photography enhancement for better visual quality.

## Limitations

- Works only with grayscale images (color images are converted to grayscale)
- No save functionality for processed images
- Basic implementation without advanced parameter tuning
