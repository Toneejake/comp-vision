import tkinter as tk
from tkinter import filedialog, Scale, HORIZONTAL, Label, Entry, Button
from PIL import Image, ImageTk
import cv2
import numpy as np

class ImageEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Editor")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0") # Light gray background

        self.original_image = None
        self.processed_image = None
        self.cv_image = None # OpenCV image for processing

        # UI Elements
        self.create_widgets()

    def create_widgets(self):
        # --- Left Panel: Image Input and Settings ---
        left_panel = tk.Frame(self.root, bg="#e0e0e0", width=400, padx=10, pady=10)
        left_panel.pack(side=tk.LEFT, fill=tk.Y)

        # Image Input
        tk.Label(left_panel, text="Image Input", font=("Arial", 14, "bold"), bg="#e0e0e0").pack(pady=10)
        tk.Button(left_panel, text="Load Image", command=self.load_image, bg="#d0d0d0", fg="black", font=("Arial", 12)).pack(pady=5)

        # Image Settings
        settings_frame = tk.LabelFrame(left_panel, text="Image Settings", font=("Arial", 12, "bold"), bg="#e0e0e0", padx=10, pady=10)
        settings_frame.pack(pady=20, fill=tk.X)

        # Resize Settings (Sliders and Input Fields)
        resize_frame = tk.LabelFrame(settings_frame, text="Resize", font=("Arial", 10, "bold"), bg="#e0e0e0", padx=5, pady=5)
        resize_frame.pack(pady=10, fill=tk.X)

        tk.Label(resize_frame, text="Width (%):", bg="#e0e0e0").grid(row=0, column=0, sticky=tk.W)
        self.h_scale_slider = Scale(resize_frame, from_=10, to=200, orient=HORIZONTAL, command=self.update_resize_entries, bg="#e0e0e0", highlightbackground="#e0e0e0", length=150)
        self.h_scale_slider.set(100)
        self.h_scale_slider.grid(row=0, column=1, padx=5, sticky=tk.W)
        self.resize_w_entry = Entry(resize_frame, width=8)
        self.resize_w_entry.grid(row=0, column=2, padx=5, sticky=tk.E)
        self.resize_w_entry.bind("<Return>", self.apply_transformations)

        tk.Label(resize_frame, text="Height (%):", bg="#e0e0e0").grid(row=1, column=0, sticky=tk.W)
        self.v_scale_slider = Scale(resize_frame, from_=10, to=200, orient=HORIZONTAL, command=self.update_resize_entries, bg="#e0e0e0", highlightbackground="#e0e0e0", length=150)
        self.v_scale_slider.set(100)
        self.v_scale_slider.grid(row=1, column=1, padx=5, sticky=tk.W)
        self.resize_h_entry = Entry(resize_frame, width=8)
        self.resize_h_entry.grid(row=1, column=2, padx=5, sticky=tk.E)
        self.resize_h_entry.bind("<Return>", self.apply_transformations)

        tk.Button(resize_frame, text="Apply Resize", command=self.apply_transformations, bg="#d0d0d0", fg="black", font=("Arial", 10)).grid(row=2, column=0, columnspan=3, pady=5)

        # Color Extraction (Layering)
        color_extract_frame = tk.LabelFrame(left_panel, text="Color Extraction", font=("Arial", 12, "bold"), bg="#e0e0e0", padx=10, pady=10)
        color_extract_frame.pack(pady=20, fill=tk.X)

        tk.Button(color_extract_frame, text="Extract Red", command=self.extract_red_channel, bg="#d0d0d0", fg="black", font=("Arial", 10)).pack(pady=2, fill=tk.X)
        tk.Button(color_extract_frame, text="Extract Green", command=self.extract_green_channel, bg="#d0d0d0", fg="black", font=("Arial", 10)).pack(pady=2, fill=tk.X)
        tk.Button(color_extract_frame, text="Extract Blue", command=self.extract_blue_channel, bg="#d0d0d0", fg="black", font=("Arial", 10)).pack(pady=2, fill=tk.X)
        tk.Button(color_extract_frame, text="Extract Yellow", command=self.extract_yellow_color, bg="#d0d0d0", fg="black", font=("Arial", 10)).pack(pady=2, fill=tk.X)
        tk.Button(color_extract_frame, text="Extract Cyan", command=self.extract_cyan_color, bg="#d0d0d0", fg="black", font=("Arial", 10)).pack(pady=2, fill=tk.X)

        # Background Remover (simple approach)
        tk.Button(left_panel, text="Remove Background (Simple)", command=self.remove_background_simple, bg="#d0d0d0", fg="black", font=("Arial", 12)).pack(pady=10)
        tk.Label(left_panel, text="(Note: Simple background removal may not be perfect)", font=("Arial", 9), bg="#e0e0e0").pack()


        # --- Right Panel: Image Display ---
        right_panel = tk.Frame(self.root, bg="#f0f0f0", padx=10, pady=10)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Input Image Display (Canvas for Cropping)
        tk.Label(right_panel, text="Input Image (Drag to Crop)", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        self.image_canvas = tk.Canvas(right_panel, bg="#cccccc", width=400, height=300, bd=2, relief="sunken")
        self.image_canvas.pack(pady=5, padx=5)
        self.image_canvas.bind("<Button-1>", self.start_crop)
        self.image_canvas.bind("<B1-Motion>", self.drag_crop)
        self.image_canvas.bind("<ButtonRelease-1>", self.end_crop)

        self.crop_rect = None
        self.start_x = None
        self.start_y = None
        self.end_x = None
        self.end_y = None
        self.canvas_image_id = None

        # Output Image Display
        tk.Label(right_panel, text="Output Image", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        self.output_image_label = Label(right_panel, bg="#cccccc", width=400, height=300)
        self.output_image_label.pack(pady=5, padx=5)

    def load_image(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            # Load with PIL for Tkinter display
            pil_image = Image.open(file_path)
            self.original_image = pil_image.copy()

            # Convert to OpenCV format (BGR)
            self.cv_image = cv2.imread(file_path)
            if self.cv_image is None:
                print("Error: Could not load image with OpenCV.")
                return

            self.display_image_on_canvas(self.original_image)
            self.apply_transformations() # Apply initial transformations

    def display_image_on_canvas(self, pil_img):
        if pil_img:
            canvas_width = self.image_canvas.winfo_width()
            canvas_height = self.image_canvas.winfo_height()
            if canvas_width == 1 or canvas_height == 1: # Default size before widget is rendered
                canvas_width = 400
                canvas_height = 300

            img_width, img_height = pil_img.size
            ratio = min(canvas_width / img_width, canvas_height / img_height)
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)

            self.display_pil_image = pil_img.resize((new_width, new_height), Image.LANCZOS)
            self.tk_canvas_image = ImageTk.PhotoImage(self.display_pil_image)

            if self.canvas_image_id:
                self.image_canvas.delete(self.canvas_image_id)
            self.canvas_image_id = self.image_canvas.create_image(canvas_width/2, canvas_height/2, image=self.tk_canvas_image, anchor=tk.CENTER)
            self.image_canvas.config(scrollregion=self.image_canvas.bbox(tk.ALL))

            # Store original image dimensions on canvas for accurate crop calculation
            self.canvas_img_original_width = img_width
            self.canvas_img_original_height = img_height
            self.canvas_img_display_width = new_width
            self.canvas_img_display_height = new_height
            self.canvas_img_ratio = ratio

    def display_image_on_label(self, pil_img, label_widget):
        if pil_img:
            label_width = label_widget.winfo_width()
            label_height = label_widget.winfo_height()
            if label_width == 1 or label_height == 1:
                label_width = 400
                label_height = 300

            img_width, img_height = pil_img.size
            ratio = min(label_width / img_width, label_height / img_height)
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)

            resized_img = pil_img.resize((new_width, new_height), Image.LANCZOS)
            tk_image = ImageTk.PhotoImage(resized_img)
            label_widget.config(image=tk_image)
            label_widget.image = tk_image # Keep a reference!

    def update_resize_entries(self, event=None):
        if self.original_image is None:
            return

        h_scale = self.h_scale_slider.get() / 100.0
        v_scale = self.v_scale_slider.get() / 100.0

        new_width = int(self.original_image.size[0] * h_scale)
        new_height = int(self.original_image.size[1] * v_scale)

        self.resize_w_entry.delete(0, tk.END)
        self.resize_w_entry.insert(0, str(new_width))
        self.resize_h_entry.delete(0, tk.END)
        self.resize_h_entry.insert(0, str(new_height))

        self.apply_transformations()

    def start_crop(self, event):
        if self.cv_image is None:
            return
        self.start_x = self.image_canvas.canvasx(event.x)
        self.start_y = self.image_canvas.canvasy(event.y)
        if self.crop_rect:
            self.image_canvas.delete(self.crop_rect)
        self.crop_rect = self.image_canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline="red", width=2)

    def drag_crop(self, event):
        if self.cv_image is None or self.start_x is None:
            return
        cur_x = self.image_canvas.canvasx(event.x)
        cur_y = self.image_canvas.canvasy(event.y)
        self.image_canvas.coords(self.crop_rect, self.start_x, self.start_y, cur_x, cur_y)

    def end_crop(self, event):
        if self.cv_image is None or self.start_x is None:
            return
        self.end_x = self.image_canvas.canvasx(event.x)
        self.end_y = self.image_canvas.canvasy(event.y)

        # Ensure start/end are correctly ordered
        x1, y1 = min(self.start_x, self.end_x), min(self.start_y, self.end_y)
        x2, y2 = max(self.start_x, self.end_x), max(self.start_y, self.end_y)

        # Convert canvas coordinates back to original image coordinates
        # Calculate offset of the displayed image on the canvas
        canvas_center_x = self.image_canvas.winfo_width() / 2
        canvas_center_y = self.image_canvas.winfo_height() / 2
        img_x_on_canvas = canvas_center_x - (self.canvas_img_display_width / 2)
        img_y_on_canvas = canvas_center_y - (self.canvas_img_display_height / 2)

        # Adjust crop coordinates relative to the displayed image
        crop_x_display = x1 - img_x_on_canvas
        crop_y_display = y1 - img_y_on_canvas
        crop_w_display = x2 - x1
        crop_h_display = y2 - y1

        # Scale back to original image dimensions
        if self.canvas_img_ratio > 0:
            self.crop_x = int(crop_x_display / self.canvas_img_ratio)
            self.crop_y = int(crop_y_display / self.canvas_img_ratio)
            self.crop_w = int(crop_w_display / self.canvas_img_ratio)
            self.crop_h = int(crop_h_display / self.canvas_img_ratio)
        else:
            self.crop_x, self.crop_y, self.crop_w, self.crop_h = 0, 0, self.cv_image.shape[1], self.cv_image.shape[0]

        # Clear crop rectangle
        if self.crop_rect:
            self.image_canvas.delete(self.crop_rect)
            self.crop_rect = None
        self.start_x, self.start_y, self.end_x, self.end_y = None, None, None, None

        self.apply_transformations()

    def apply_transformations(self, event=None):
        if self.cv_image is None:
            return

        current_image = self.cv_image.copy()

        # 1. Resize (from Entry fields or sliders)
        try:
            resize_w = int(self.resize_w_entry.get()) if self.resize_w_entry.get() else 0
            resize_h = int(self.resize_h_entry.get()) if self.resize_h_entry.get() else 0

            if resize_w > 0 and resize_h > 0:
                current_image = cv2.resize(current_image, (resize_w, resize_h), interpolation=cv2.INTER_AREA)
            else: # Fallback to slider values if entries are empty
                h_scale = self.h_scale_slider.get() / 100.0
                v_scale = self.v_scale_slider.get() / 100.0
                if h_scale != 1.0 or v_scale != 1.0:
                    new_width = int(current_image.shape[1] * h_scale)
                    new_height = int(current_image.shape[0] * v_scale)
                    current_image = cv2.resize(current_image, (new_width, new_height), interpolation=cv2.INTER_AREA)

        except ValueError:
            print("Invalid resize input. Please enter integers.")
            # If invalid, use current image without resizing
            pass

        # 2. Crop (from drag-to-crop)
        if hasattr(self, 'crop_x') and self.crop_w > 0 and self.crop_h > 0:
            x = max(0, self.crop_x)
            y = max(0, self.crop_y)
            w = min(self.crop_w, current_image.shape[1] - x)
            h = min(self.crop_h, current_image.shape[0] - y)
            if w > 0 and h > 0:
                current_image = current_image[y:y+h, x:x+w]
            # Reset crop coordinates after applying
            self.crop_x, self.crop_y, self.crop_w, self.crop_h = 0, 0, 0, 0


        self.processed_image = Image.fromarray(cv2.cvtColor(current_image, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)

    def extract_red_channel(self):
        if self.cv_image is None:
            return
        b, g, r = cv2.split(self.cv_image)
        # Create a blank image with only the red channel
        red_channel_image = cv2.merge([np.zeros_like(b), np.zeros_like(g), r])
        self.processed_image = Image.fromarray(cv2.cvtColor(red_channel_image, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)

    def extract_green_channel(self):
        if self.cv_image is None:
            return
        b, g, r = cv2.split(self.cv_image)
        green_channel_image = cv2.merge([np.zeros_like(b), g, np.zeros_like(r)])
        self.processed_image = Image.fromarray(cv2.cvtColor(green_channel_image, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)

    def extract_blue_channel(self):
        if self.cv_image is None:
            return
        b, g, r = cv2.split(self.cv_image)
        blue_channel_image = cv2.merge([b, np.zeros_like(g), np.zeros_like(r)])
        self.processed_image = Image.fromarray(cv2.cvtColor(blue_channel_image, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)

    def extract_yellow_color(self):
        if self.cv_image is None:
            return
        hsv = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2HSV)
        # Define range for yellow color in HSV
        lower_yellow = np.array([20, 100, 100])
        upper_yellow = np.array([30, 255, 255])
        mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
        result = cv2.bitwise_and(self.cv_image, self.cv_image, mask=mask)
        self.processed_image = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)

    def extract_cyan_color(self):
        if self.cv_image is None:
            return
        hsv = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2HSV)
        # Define range for cyan color in HSV
        lower_cyan = np.array([85, 100, 100])
        upper_cyan = np.array([95, 255, 255])
        mask = cv2.inRange(hsv, lower_cyan, upper_cyan)
        result = cv2.bitwise_and(self.cv_image, self.cv_image, mask=mask)
        self.processed_image = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)

    def remove_background_simple(self):
        if self.cv_image is None:
            return

        # A very simple background removal: assume background is a dominant color
        # This is a placeholder and will likely not work well for complex images.
        # For robust background removal, more advanced techniques (e.g., GrabCut, deep learning models) are needed.

        # Convert image to grayscale
        gray = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2GRAY)

        # Apply a threshold to create a mask (this is highly dependent on image content)
        # You might need to adjust the threshold value (e.g., 200) based on your images
        _, mask = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

        # Invert the mask if the background is dark
        # mask = cv2.bitwise_not(mask)

        # Create a 3-channel mask
        mask_3_channel = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

        # Apply the mask to the original image
        result = cv2.bitwise_and(self.cv_image, mask_3_channel)

        # Convert to PIL for display
        self.processed_image = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        self.display_image_on_label(self.processed_image, self.output_image_label)


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEditorApp(root)
    root.mainloop()
