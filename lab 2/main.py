import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk
import cv2
import numpy as np
from image_processor import ImageProcessor

class ImageFilterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Filter Application")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 800)
        
        self.processor = ImageProcessor()
        self.original_image = None
        self.processed_images = {}
        
        self.setup_ui()
    
    def setup_ui(self):
        # Create a main container with scrollbar
        self.main_container = ttk.Frame(self.root)
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create canvas and scrollbar for scrolling
        self.canvas = tk.Canvas(self.main_container)
        scrollbar = ttk.Scrollbar(self.main_container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Create main frame inside scrollable frame
        main_frame = ttk.Frame(self.scrollable_frame, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Image Filter Application", font=("Arial", 18, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Upload button
        upload_btn = ttk.Button(main_frame, text="Upload Image", command=self.upload_image, width=20)
        upload_btn.pack(pady=(0, 20))
        
        # Create sections frame
        self.sections_frame = ttk.Frame(main_frame)
        self.sections_frame.pack(fill=tk.BOTH, expand=True)
        
        # Section 1: Identity filter
        self.create_section(self.sections_frame, "1. Identity Filter", "identity", 0, 0)
        
        # Section 2: Blur filters
        blur_frame = self.create_section_group(self.sections_frame, "2. Blur Filters", 1, 0)
        self.create_subsection(blur_frame, "Box Blur", "box_blur", 0, 0)
        self.create_subsection(blur_frame, "Gaussian Blur", "gaussian_blur", 0, 1)
        self.create_subsection(blur_frame, "Median Blur", "median_blur", 0, 2)
        
        # Section 3: Sharpening filters
        self.create_section(self.sections_frame, "3. Sharpening Filters - Emboss", "emboss", 2, 0)
        
        # Section 4: Edge detection
        edge_frame = self.create_section_group(self.sections_frame, "4. Edge Detection", 3, 0)
        self.create_subsection(edge_frame, "Sobel", "sobel", 0, 0)
        self.create_subsection(edge_frame, "Canny", "canny", 0, 1)
        self.create_subsection(edge_frame, "Gaussian Edge", "gaussian_edge", 0, 2)
        
        # Bind mousewheel to canvas for scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def create_section_group(self, parent, title, row, column):
        # Create a frame for the section group
        group_frame = ttk.LabelFrame(parent, text=title, padding="10")
        group_frame.grid(row=row, column=column, sticky="ew", padx=10, pady=10)
        group_frame.columnconfigure(0, weight=1)
        group_frame.columnconfigure(1, weight=1)
        group_frame.columnconfigure(2, weight=1)
        return group_frame
    
    def create_section(self, parent, title, image_key, row, column):
        # Create a frame for the section
        section_frame = ttk.LabelFrame(parent, text=title, padding="10")
        section_frame.grid(row=row, column=column, sticky="ew", padx=10, pady=10)
        section_frame.columnconfigure(0, weight=1)
        
        # Canvas for image
        canvas = tk.Canvas(section_frame, width=400, height=300, bg="lightgray", relief="sunken", bd=1)
        canvas.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        
        # Store canvas reference
        setattr(self, f"{image_key}_canvas", canvas)
        
        return section_frame
    
    def create_subsection(self, parent, title, image_key, row, column):
        # Create a frame for the subsection
        subsection_frame = ttk.Frame(parent)
        subsection_frame.grid(row=row, column=column, padx=10, pady=5, sticky="nsew")
        subsection_frame.columnconfigure(0, weight=1)
        
        # Title label
        title_label = ttk.Label(subsection_frame, text=title, font=("Arial", 10, "bold"))
        title_label.grid(row=0, column=0, pady=(0, 5))
        
        # Canvas for image
        canvas = tk.Canvas(subsection_frame, width=250, height=200, bg="lightgray", relief="sunken", bd=1)
        canvas.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        
        # Store canvas reference
        setattr(self, f"{image_key}_canvas", canvas)
        
        return subsection_frame
    
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        
        if file_path:
            # Load image using OpenCV
            self.original_image = cv2.imread(file_path)
            if self.original_image is not None:
                # Process all filters
                self.processed_images = self.processor.process_all_filters(self.original_image)
                
                # Display all images
                self.display_images()
    
    def display_images(self):
        if self.original_image is not None:
            # Display identity filter
            self.display_image_on_canvas(self.processed_images['identity'], self.identity_canvas)
            
            # Display blur filters
            self.display_image_on_canvas(self.processed_images['box_blur'], self.box_blur_canvas)
            self.display_image_on_canvas(self.processed_images['gaussian_blur'], self.gaussian_blur_canvas)
            self.display_image_on_canvas(self.processed_images['median_blur'], self.median_blur_canvas)
            
            # Display sharpening filters
            self.display_image_on_canvas(self.processed_images['emboss'], self.emboss_canvas)
            
            # Display edge detection filters
            self.display_image_on_canvas(self.processed_images['sobel'], self.sobel_canvas)
            self.display_image_on_canvas(self.processed_images['canny'], self.canny_canvas)
            self.display_image_on_canvas(self.processed_images['gaussian_edge'], self.gaussian_edge_canvas)
    
    def display_image_on_canvas(self, image, canvas):
        # Convert BGR to RGB
        if len(image.shape) == 3:
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        else:
            rgb_image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        
        # Get canvas dimensions
        canvas_w = canvas.winfo_width() if canvas.winfo_width() > 1 else int(canvas.cget("width"))
        canvas_h = canvas.winfo_height() if canvas.winfo_height() > 1 else int(canvas.cget("height"))
        
        # Handle case where canvas dimensions are not yet set
        if canvas_w <= 1 or canvas_h <= 1:
            canvas_w = int(canvas.cget("width"))
            canvas_h = int(canvas.cget("height"))
        
        # Resize image to fit canvas
        h, w = rgb_image.shape[:2]
        
        # Calculate resize ratio
        ratio = min(canvas_w/w, canvas_h/h)
        new_w, new_h = int(w*ratio), int(h*ratio)
        
        resized_image = cv2.resize(rgb_image, (new_w, new_h))
        
        # Convert to PIL Image and then to PhotoImage
        pil_image = Image.fromarray(resized_image)
        photo_image = ImageTk.PhotoImage(pil_image)
        
        # Clear canvas and display image
        canvas.delete("all")
        x = (canvas_w - new_w) // 2
        y = (canvas_h - new_h) // 2
        canvas.create_image(x, y, anchor=tk.NW, image=photo_image)
        
        # Keep a reference to avoid garbage collection
        canvas.image = photo_image

def main():
    root = tk.Tk()
    app = ImageFilterApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
