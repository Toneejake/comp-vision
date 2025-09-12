# Computer Vision Laboratory Activities

This repository contains my laboratory activities for the Computer Vision subject. It includes two practical projects that demonstrate various image processing techniques using Python, OpenCV, and Tkinter.

## Laboratory Activities

### Lab 1: Image Editor
A GUI-based image editor with essential image manipulation features:
- Image loading and display
- Resize functionality with both slider controls and manual input
- Color channel extraction (Red, Green, Blue, Yellow, Cyan)
- Simple background removal
- Interactive cropping tool (drag-to-crop)

### Lab 2: Image Filter Application
An advanced image processing application with multiple filtering capabilities:
- Identity filter (original image display)
- Blur filters (Box, Gaussian, Median)
- Sharpening filters (Emboss)
- Edge detection algorithms (Sobel, Canny, Gaussian-based)

### Lab 3: Histogram Equalization and Contrast Adjustment
An application demonstrating histogram-based image enhancement techniques:
- Global histogram equalization for overall contrast improvement
- CLAHE (Contrast Limited Adaptive Histogram Equalization) for localized enhancement
- Visual comparison of different enhancement methods
- Histogram visualization for analyzing pixel distribution changes

## Prerequisites

- Python 3.6 or higher
- OpenCV
- NumPy
- Pillow (PIL)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Toneejake/comp-vision.git
   ```

2. Navigate to the specific lab directory you want to run:
   ```bash
   cd comp-vision/lab1
   # or
   cd comp-vision/lab2
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
   Note: Lab 1 and Lab 2 have the same requirements. A single requirements.txt is provided in the lab2 directory.

## Usage

### Running Lab 1
```bash
cd lab1
python image_editor.py
```

### Running Lab 2
```bash
cd lab2
python main.py
```

### Running Lab 3
```bash
cd lab3
python histogram_equalization.py
```

## Features Overview

Both applications feature user-friendly graphical interfaces built with Tkinter, allowing for interactive experimentation with computer vision techniques.

## Repository Structure

```
comp-vision/
├── README.md          # Main repository documentation
├── lab1/              # First laboratory activity
│   ├── README.md      # Lab 1 documentation
│   └── image_editor.py # Lab 1 implementation
├── lab2/              # Second laboratory activity
│   ├── README.md      # Lab 2 documentation
│   ├── main.py        # Main application entry point
│   ├── image_processor.py # Image processing functions
│   └── requirements.txt # Python package requirements
└── lab3/              # Third laboratory activity
    ├── README.md      # Lab 3 documentation
    └── histogram_equalization.py # Lab 3 implementation
