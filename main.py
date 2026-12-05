import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import cv2
import numpy as np
from PIL import Image, ImageTk
import matplotlib.pyplot as plt

from modules.transformations import negative, log_transform, gamma_transform, zoom_image
from modules.enhancement import histogram_equalization, auto_contrast, grayscale
from modules.filtering import mean_filter, gaussian_filter, median_filter, sharpen
from modules.edge_detection import sobel, prewitt, canny
from modules.segmentation import binary_threshold, otsu_threshold, adaptive_threshold
from modules.morphology import erode, dilate, opening, closing
from modules.color_processing import (show_red_channel,
    show_green_channel, show_blue_channel, hsv_visualization, paper_color_mask)

APP_TITLE = "ManuscriptX | Digital Document Preservation Laboratory"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

class ManuscriptXApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1240x800")
        self.root.minsize(1000, 680)
        self.root.configure(bg="#eee9df")

        self.original = None
        self.current = None
        self.original_path = None
        self.tk_original = None
        self.tk_processed = None

        self._style()
        self._build_ui()
        self._show_placeholder()

    def _style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#eee9df")
        style.configure("Panel.TFrame", background="#fbf9f4")
        style.configure("TLabel", background="#eee9df", foreground="#302b25", font=("Segoe UI", 10))
        style.configure("Heading.TLabel", font=("Segoe UI", 19, "bold"), foreground="#302b25")
        style.configure("Sub.TLabel", font=("Segoe UI", 9), foreground="#776d60")
        style.configure("TButton", font=("Segoe UI", 9), padding=7)
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=9)
        style.configure("TCombobox", padding=5)

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#3d332b", height=76)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="ManuscriptX", bg="#3d332b", fg="#fffaf0",
                 font=("Georgia", 22, "bold")).pack(anchor="w", padx=22, pady=(10, 0))
        tk.Label(header, text="ANCIENT DOCUMENT PRESERVATION & DIGITAL RESTORATION",
                 bg="#3d332b", fg="#d9cbb6", font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=24)

        toolbar = ttk.Frame(self.root, padding=(16, 12))
        toolbar.pack(fill="x")
        ttk.Button(toolbar, text="＋ Upload Document", style="Accent.TButton",
                   command=self.upload).pack(side="left", padx=(0, 8))
        ttk.Button(toolbar, text="↶ Reset", command=self.reset).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Auto Restore", style="Accent.TButton",
                   command=self.auto_restore).pack(side="left", padx=4)
        ttk.Button(toolbar, text="View Histogram", command=self.show_histogram).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Save Result", command=self.save_result).pack(side="right", padx=4)

        body = ttk.Frame(self.root, padding=(16, 0, 16, 12))
        body.pack(fill="both", expand=True)

        controls = ttk.Frame(body, style="Panel.TFrame", padding=14)
        controls.pack(side="left", fill="y", padx=(0, 12))
        tk.Label(controls, text="PROCESSING LAB", bg="#fbf9f4", fg="#6e5946",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 8))

        tk.Label(controls, text="Operation category", bg="#fbf9f4",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.category = tk.StringVar(value="Image Enhancement")
        self.category_box = ttk.Combobox(controls, textvariable=self.category, state="readonly",
            values=["Intensity Transformations", "Image Enhancement", "Spatial Filtering",
                    "Edge Detection", "Image Segmentation", "Morphological Operations",
                    "Color Image Processing"], width=27)
        self.category_box.pack(fill="x", pady=(4, 10))
        self.category_box.bind("<<ComboboxSelected>>", self.update_operations)

        tk.Label(controls, text="Select operation", bg="#fbf9f4",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.operation = tk.StringVar()
        self.operation_box = ttk.Combobox(controls, textvariable=self.operation,
                                           state="readonly", width=27)
        self.operation_box.pack(fill="x", pady=(4, 10))
        self.update_operations()

        tk.Label(controls, text="Parameter (if applicable)", bg="#fbf9f4",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.parameter = tk.StringVar(value="1.5")
        ttk.Entry(controls, textvariable=self.parameter, width=30).pack(fill="x", pady=(4, 3))
        tk.Label(controls, text="Gamma: 1.0 | Zoom: 1.5 | Threshold: 150",
                 bg="#fbf9f4", fg="#887d70", font=("Segoe UI", 8)).pack(anchor="w", pady=(0, 12))

        ttk.Button(controls, text="Apply Operation", style="Accent.TButton",
                   command=self.apply_operation).pack(fill="x", pady=(2, 7))
        ttk.Separator(controls).pack(fill="x", pady=10)
        tk.Label(controls, text="QUICK INFORMATION", bg="#fbf9f4", fg="#6e5946",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.info = tk.Label(controls, text="No document loaded.", bg="#fbf9f4",
                             fg="#6f665c", justify="left", wraplength=220,
                             font=("Segoe UI", 9))
        self.info.pack(anchor="w", pady=7)

        workspace = ttk.Frame(body)
        workspace.pack(side="left", fill="both", expand=True)
        previews = ttk.Frame(workspace)
        previews.pack(fill="both", expand=True)

        self.original_panel = self._make_preview_panel(previews, "ORIGINAL DOCUMENT")
        self.original_panel.pack(side="left", fill="both", expand=True, padx=(0, 6))
        self.processed_panel = self._make_preview_panel(previews, "PROCESSED DOCUMENT")
        self.processed_panel.pack(side="left", fill="both", expand=True, padx=(6, 0))

        footer = tk.Frame(self.root, bg="#ddd4c7", height=28)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)
        self.status = tk.Label(footer, text="Ready  |  Upload a scanned document or photograph to begin.",
                               bg="#ddd4c7", fg="#554b40", font=("Segoe UI", 8))
        self.status.pack(side="left", padx=16, pady=5)

    def _make_preview_panel(self, parent, title):
        panel = tk.Frame(parent, bg="#fbf9f4", bd=1, relief="solid")
        tk.Label(panel, text=title, bg="#fbf9f4", fg="#6e5946",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=10, pady=9)
        label = tk.Label(panel, text="Upload a document to preview",
                         bg="#e8e1d6", fg="#817567", font=("Segoe UI", 10),
                         compound="center")
        label.pack(fill="both", expand=True, padx=9, pady=(0, 9))
        panel.preview_label = label
        return panel

    def _show_placeholder(self):
        pass

    def update_operations(self, event=None):
        choices = {
            "Intensity Transformations": ["Negative Transformation", "Log Transformation",
                "Gamma Transformation", "Image Zooming"],
            "Image Enhancement": ["Histogram Equalization", "Grayscale Conversion", "Auto Contrast"],
            "Spatial Filtering": ["Mean Filter", "Gaussian Filter", "Median Filter", "Sharpening Filter"],
            "Edge Detection": ["Sobel Edge Detection", "Prewitt Edge Detection", "Canny Edge Detection"],
            "Image Segmentation": ["Binary Thresholding", "Otsu Thresholding", "Adaptive Thresholding"],
            "Morphological Operations": ["Erosion", "Dilation", "Opening", "Closing"],
            "Color Image Processing": ["Red Channel", "Green Channel", "Blue Channel",
                "HSV Visualization", "Paper Color Mask"]
        }
        self.operation_box["values"] = choices.get(self.category.get(), [])
        if self.operation_box["values"]:
            self.operation.set(self.operation_box["values"][0])

    def upload(self):
        path = filedialog.askopenfilename(
            title="Select a document image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.tif *.tiff"),
                       ("All files", "*.*")])
        if not path:
            return
        image = cv2.imread(path, cv2.IMREAD_COLOR)
        if image is None:
            messagebox.showerror("Unable to open image", "This file could not be read as an image.")
            return
        self.original = image
        self.current = image.copy()
        self.original_path = path
        self._refresh_previews()
        h, w = image.shape[:2]
        self.info.config(text=f"File: {os.path.basename(path)}\nDimensions: {w} × {h}\n"
                              f"Channels: {image.shape[2] if image.ndim == 3 else 1}\n"
                              f"Current result: Original image")
        self.status.config(text=f"Loaded: {os.path.basename(path)}")

    def _fit_image(self, image, max_size=(520, 570)):
        if image.ndim == 2:
            display = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        else:
            display = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(display)
        pil.thumbnail(max_size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(pil)

    def _refresh_previews(self):
        if self.original is None:
            return
        self.tk_original = self._fit_image(self.original)
        self.tk_processed = self._fit_image(self.current)
        self.original_panel.preview_label.config(image=self.tk_original, text="")
        self.processed_panel.preview_label.config(image=self.tk_processed, text="")

    def _require_image(self):
        if self.original is None:
            messagebox.showinfo("No document", "Please upload a document image first.")
            return False
        return True

    def apply_operation(self):
        if not self._require_image():
            return
        name = self.operation.get()
        try:
            if name == "Negative Transformation":
                result = negative(self.current)
            elif name == "Log Transformation":
                result = log_transform(self.current)
            elif name == "Gamma Transformation":
                result = gamma_transform(self.current, float(self.parameter.get()))
            elif name == "Image Zooming":
                result = zoom_image(self.current, float(self.parameter.get()))
            elif name == "Histogram Equalization":
                result = histogram_equalization(self.current)
            elif name == "Grayscale Conversion":
                result = grayscale(self.current)
            elif name == "Auto Contrast":
                result = auto_contrast(self.current)
            elif name == "Mean Filter":
                result = mean_filter(self.current)
            elif name == "Gaussian Filter":
                result = gaussian_filter(self.current)
            elif name == "Median Filter":
                result = median_filter(self.current)
            elif name == "Sharpening Filter":
                result = sharpen(self.current)
            elif name == "Sobel Edge Detection":
                result = sobel(self.current)
            elif name == "Prewitt Edge Detection":
                result = prewitt(self.current)
            elif name == "Canny Edge Detection":
                result = canny(self.current)
            elif name == "Binary Thresholding":
                result = binary_threshold(self.current, float(self.parameter.get()))
            elif name == "Otsu Thresholding":
                result = otsu_threshold(self.current)
            elif name == "Adaptive Thresholding":
                result = adaptive_threshold(self.current)
            elif name == "Erosion":
                result = erode(self.current)
            elif name == "Dilation":
                result = dilate(self.current)
            elif name == "Opening":
                result = opening(self.current)
            elif name == "Closing":
                result = closing(self.current)
            elif name == "Red Channel":
                result = show_red_channel(self.current)
            elif name == "Green Channel":
                result = show_green_channel(self.current)
            elif name == "Blue Channel":
                result = show_blue_channel(self.current)
            elif name == "HSV Visualization":
                result = hsv_visualization(self.current)
            elif name == "Paper Color Mask":
                result = paper_color_mask(self.current)
            else:
                raise ValueError("Please select a valid operation.")
            self.current = result
            self._refresh_previews()
            h, w = result.shape[:2]
            self.status.config(text=f"Applied: {name}  |  Output dimensions: {w} × {h}")
            self.info.config(text=f"File: {os.path.basename(self.original_path)}\n"
                                  f"Output dimensions: {w} × {h}\nLast operation: {name}\n"
                                  "Tip: Reset to return to the original before trying another operation.")
        except Exception as exc:
            messagebox.showerror("Processing error", str(exc))

    def auto_restore(self):
        if not self._require_image():
            return
        try:
            # Conservative general-purpose workflow: contrast normalization,
            # grayscale conversion, denoising and adaptive binarization.
            result = self.original.copy()
            if result.ndim == 3:
                result = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
            result = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(result)
            result = cv2.medianBlur(result, 3)
            result = cv2.adaptiveThreshold(result, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                           cv2.THRESH_BINARY, 31, 12)
            self.current = result
            self._refresh_previews()
            self.status.config(text="Auto Restore completed: grayscale → local contrast → denoising → adaptive threshold")
            self.info.config(text="Auto Restore workflow:\n1. Grayscale conversion\n2. Local contrast enhancement\n3. Median noise reduction\n4. Adaptive thresholding\n\nReview the result; different documents may need different settings.")
        except Exception as exc:
            messagebox.showerror("Auto Restore error", str(exc))

    def reset(self):
        if self.original is None:
            return
        self.current = self.original.copy()
        self._refresh_previews()
        self.status.config(text="Reset complete: original image restored.")
        self.info.config(text=f"File: {os.path.basename(self.original_path)}\n"
                              f"Dimensions: {self.original.shape[1]} × {self.original.shape[0]}\n"
                              "Current result: Original image")

    def save_result(self):
        if not self._require_image():
            return
        path = filedialog.asksaveasfilename(
            title="Save processed document",
            initialdir=OUTPUT_DIR,
            initialfile="manuscriptx_restored.png",
            defaultextension=".png",
            filetypes=[("PNG image", "*.png"), ("JPEG image", "*.jpg"), ("BMP image", "*.bmp")])
        if not path:
            return
        try:
            if not cv2.imwrite(path, self.current):
                raise IOError("OpenCV could not save this image.")
            self.status.config(text=f"Saved result: {path}")
            messagebox.showinfo("Saved", f"Processed image saved successfully:\n{path}")
        except Exception as exc:
            messagebox.showerror("Save error", str(exc))

    def show_histogram(self):
        if not self._require_image():
            return
        image = self.current
        gray = image if image.ndim == 2 else cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        plt.close("ManuscriptX - Intensity Histogram")
        plt.figure("ManuscriptX - Intensity Histogram", figsize=(8, 4.5))
        plt.hist(gray.ravel(), bins=256, range=(0, 256))
        plt.title("Grayscale Intensity Histogram")
        plt.xlabel("Pixel intensity")
        plt.ylabel("Number of pixels")
        plt.xlim([0, 256])
        plt.tight_layout()
        plt.show(block=False)

def main():
    root = tk.Tk()
    ManuscriptXApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
