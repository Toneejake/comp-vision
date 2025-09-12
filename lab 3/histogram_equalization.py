import cv2
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, Label, Button, filedialog
from PIL import Image, ImageTk

class HistogramEqualizationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Histogram Equalization and Contrast Adjustment")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0")

        self.original_image = None
        self.gray_image = None
        self.equalized_image = None
        self.clahe_image = None

        self.create_widgets()

    def create_widgets(self):
        # Title
        title_label = Label(self.root, text="Histogram Equalization and Contrast Adjustment", 
                           font=("Arial", 16, "bold"), bg="#f0f0f0")
        title_label.pack(pady=10)

        # Buttons frame
        buttons_frame = Label(self.root, bg="#f0f0f0")
        buttons_frame.pack(pady=10)

        # Load image button
        load_btn = Button(buttons_frame, text="Load Image", command=self.load_image, 
                         bg="#4CAF50", fg="white", font=("Arial", 12), width=15)
        load_btn.pack(side="left", padx=10)

        # Process button
        process_btn = Button(buttons_frame, text="Process Image", command=self.process_image, 
                            bg="#2196F3", fg="white", font=("Arial", 12), width=15)
        process_btn.pack(side="left", padx=10)

        # Display frame
        display_frame = Label(self.root, bg="#f0f0f0")
        display_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Original image
        self.original_label = Label(display_frame, text="Original Image", font=("Arial", 12, "bold"), bg="#f0f0")
        self.original_label.grid(row=0, column=0, padx=10, pady=5)
        self.original_canvas = Label(display_frame, bg="#cccccc", width=300, height=250)
        self.original_canvas.grid(row=1, column=0, padx=10, pady=5)

        # Equalized image
        self.equalized_label = Label(display_frame, text="Equalized Image", font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.equalized_label.grid(row=0, column=1, padx=10, pady=5)
        self.equalized_canvas = Label(display_frame, bg="#cccccc", width=300, height=250)
        self.equalized_canvas.grid(row=1, column=1, padx=10, pady=5)

        # CLAHE image
        self.clahe_label = Label(display_frame, text="CLAHE Image", font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.clahe_label.grid(row=0, column=2, padx=10, pady=5)
        self.clahe_canvas = Label(display_frame, bg="#cccccc", width=300, height=250)
        self.clahe_canvas.grid(row=1, column=2, padx=10, pady=5)

        # Histogram frame
        histogram_frame = Label(self.root, bg="#f0f0f0")
        histogram_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Original histogram
        self.orig_hist_label = Label(histogram_frame, text="Original Histogram", font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.orig_hist_label.grid(row=0, column=0, padx=10, pady=5)
        self.orig_hist_canvas = Label(histogram_frame, bg="#ffffff", width=300, height=200)
        self.orig_hist_canvas.grid(row=1, column=0, padx=10, pady=5)

        # Equalized histogram
        self.eq_hist_label = Label(histogram_frame, text="Equalized Histogram", font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.eq_hist_label.grid(row=0, column=1, padx=10, pady=5)
        self.eq_hist_canvas = Label(histogram_frame, bg="#ffffff", width=300, height=200)
        self.eq_hist_canvas.grid(row=1, column=1, padx=10, pady=5)

        # CLAHE histogram
        self.clahe_hist_label = Label(histogram_frame, text="CLAHE Histogram", font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.clahe_hist_label.grid(row=0, column=2, padx=10, pady=5)
        self.clahe_hist_canvas = Label(histogram_frame, bg="#ffffff", width=300, height=200)
        self.clahe_hist_canvas.grid(row=1, column=2, padx=10, pady=5)

    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        
        if file_path:
            # Load image using OpenCV
            self.original_image = cv2.imread(file_path)
            if self.original_image is not None:
                # Convert to grayscale
                self.gray_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)
                # Display original image
                self.display_image(self.gray_image, self.original_canvas)

    def process_image(self):
        if self.gray_image is not None:
            # Apply global histogram equalization
            self.equalized_image = cv2.equalizeHist(self.gray_image)
            
            # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
            self.clahe_image = clahe.apply(self.gray_image)
            
            # Display processed images
            self.display_image(self.equalized_image, self.equalized_canvas)
            self.display_image(self.clahe_image, self.clahe_canvas)
            
            # Display histograms
            self.display_histogram(self.gray_image, self.orig_hist_canvas, "Original")
            self.display_histogram(self.equalized_image, self.eq_hist_canvas, "Equalized")
            self.display_histogram(self.clahe_image, self.clahe_hist_canvas, "CLAHE")

    def display_image(self, image, canvas):
        # Convert to PIL Image
        pil_image = Image.fromarray(image)
        
        # Resize to fit canvas
        canvas_width = canvas.winfo_width() if canvas.winfo_width() > 1 else 300
        canvas_height = canvas.winfo_height() if canvas.winfo_height() > 1 else 250
        
        # Handle case where canvas dimensions are not yet set
        if canvas_width <= 1 or canvas_height <= 1:
            canvas_width = 300
            canvas_height = 250
            
        img_width, img_height = pil_image.size
        ratio = min(canvas_width/img_width, canvas_height/img_height)
        new_width = int(img_width * ratio)
        new_height = int(img_height * ratio)
        
        resized_image = pil_image.resize((new_width, new_height), Image.LANCZOS)
        tk_image = ImageTk.PhotoImage(resized_image)
        
        # Clear canvas and display image
        canvas.config(image=tk_image)
        canvas.image = tk_image  # Keep a reference

    def display_histogram(self, image, canvas, title):
        # Create histogram plot
        plt.figure(figsize=(3, 2))
        plt.hist(image.ravel(), 256, [0, 256], color='gray')
        plt.title(title, fontsize=8)
        plt.xlabel('Pixel Value', fontsize=6)
        plt.ylabel('Frequency', fontsize=6)
        plt.tick_params(axis='both', which='major', labelsize=5)
        
        # Save plot to a temporary file
        plt.savefig('temp_hist.png', dpi=100, bbox_inches='tight')
        plt.close()
        
        # Load and display the histogram image
        hist_image = Image.open('temp_hist.png')
        tk_hist_image = ImageTk.PhotoImage(hist_image)
        
        # Clear canvas and display histogram
        canvas.config(image=tk_hist_image)
        canvas.image = tk_hist_image  # Keep a reference
        
        # Remove temporary file
        import os
        os.remove('temp_hist.png')

def main():
    root = Tk()
    app = HistogramEqualizationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
