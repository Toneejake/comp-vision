import cv2
import numpy as np

class ImageProcessor:
    def __init__(self):
        pass
    
    def identity_filter(self, image):
        """Identity filter - returns the original image"""
        return image.copy()
    
    def box_blur(self, image, kernel_size=5):
        """Apply box blur filter"""
        return cv2.blur(image, (kernel_size, kernel_size))
    
    def gaussian_blur(self, image, kernel_size=5, sigma_x=0):
        """Apply Gaussian blur filter"""
        return cv2.GaussianBlur(image, (kernel_size, kernel_size), sigma_x)
    
    def median_blur(self, image, kernel_size=5):
        """Apply median blur filter"""
        # Kernel size must be odd and greater than 1
        if kernel_size % 2 == 0:
            kernel_size += 1
        if kernel_size < 3:
            kernel_size = 3
        return cv2.medianBlur(image, kernel_size)
    
    def emboss_filter(self, image):
        """Apply emboss filter"""
        # Define the emboss kernel
        kernel = np.array([[-2, -1, 0],
                          [-1, 1, 1],
                          [0, 1, 2]])
        # Apply the filter
        return cv2.filter2D(image, -1, kernel)
    
    def sobel_edge_detection(self, image):
        """Apply Sobel edge detection"""
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Apply Sobel operator in X and Y directions
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        
        # Combine gradients
        sobel_combined = np.sqrt(sobel_x**2 + sobel_y**2)
        
        # Normalize to 0-255 range
        sobel_combined = np.uint8(sobel_combined * 255 / np.max(sobel_combined))
        
        # Convert back to 3 channels if needed
        if len(image.shape) == 3:
            sobel_combined = cv2.cvtColor(sobel_combined, cv2.COLOR_GRAY2BGR)
        
        return sobel_combined
    
    def canny_edge_detection(self, image, threshold1=100, threshold2=200):
        """Apply Canny edge detection"""
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Apply Canny edge detection
        edges = cv2.Canny(gray, threshold1, threshold2)
        
        # Convert back to 3 channels if needed
        if len(image.shape) == 3:
            edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        return edges
    
    def gaussian_edge_detection(self, image):
        """Apply Gaussian-based edge detection"""
        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Apply Gaussian blur first
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Apply Laplacian edge detection
        edges = cv2.Laplacian(blurred, cv2.CV_64F)
        
        # Convert to 8-bit unsigned integers
        edges = np.uint8(np.absolute(edges))
        
        # Convert back to 3 channels if needed
        if len(image.shape) == 3:
            edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        return edges
    
    def process_all_filters(self, image):
        """Process the image with all filters and return results"""
        results = {
            'original': image,
            'identity': self.identity_filter(image),
            'box_blur': self.box_blur(image),
            'gaussian_blur': self.gaussian_blur(image),
            'median_blur': self.median_blur(image),
            'emboss': self.emboss_filter(image),
            'sobel': self.sobel_edge_detection(image),
            'canny': self.canny_edge_detection(image),
            'gaussian_edge': self.gaussian_edge_detection(image)
        }
        return results
