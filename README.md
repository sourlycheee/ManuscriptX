# ManuscriptX

**Digital Document Preservation & Restoration Laboratory Using Classical Image Processing**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.10-green?logo=opencv&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

**ManuscriptX** is a lightweight, CPU-only desktop laboratory built in Python for restoring, enhancing, and analyzing degraded historical manuscripts and aged paper documents. It unifies **26 classical Digital Image Processing (DIP) operations** across **7 modular Python packages** inside an interactive dual-pane Tkinter workspace, alongside a one-click **Auto Restore** pipeline.

---

## Key Features

- **Dual-Pane Interactive Workspace (`main.py`):** Side-by-side comparison of the `ORIGINAL DOCUMENT` and `PROCESSED DOCUMENT` with live metadata (dimensions, channels, last operation) and status bar feedback.
- **26 Classical DIP Operations Across 7 Categories:** Cumulative operation chaining with parameter support (`Gamma`, `Zoom`, `Binary Threshold`) and one-click `Reset`.
- **One-Click Auto Restore Pipeline:** Automatically chains Grayscale conversion $\rightarrow$ CLAHE (`clipLimit=2.0`, `tileGridSize=(8, 8)`) $\rightarrow$ `3×3` Median Blur $\rightarrow$ Gaussian Adaptive Thresholding (`blockSize=31`, `C=12`) to separate faded ink from uneven parchment backgrounds.
- **Live Intensity Histogram:** Non-blocking 256-bin grayscale histogram inspection via Matplotlib (`View Histogram`).
- **Lossless Export:** Save processed documents directly to `outputs/` or any custom location in PNG, JPEG, or BMP format.

---

## Architecture & Modules

| Module | Exported Functions | Description |
| :--- | :--- | :--- |
| [`modules/transformations.py`](modules/transformations.py) | `negative`, `log_transform`, `gamma_transform`, `zoom_image` | Intensity inversion, log dynamic-range expansion, LUT-based gamma correction, and bicubic/area scaling (`0.1×`–`10.0×`). |
| [`modules/enhancement.py`](modules/enhancement.py) | `histogram_equalization`, `auto_contrast`, `grayscale` | Color-safe YCrCb luminance equalization, per-channel min-max normalization, and grayscale conversion. |
| [`modules/filtering.py`](modules/filtering.py) | `mean_filter`, `gaussian_filter`, `median_filter`, `sharpen` | Spatial smoothing (`3×3` mean, `5×5` Gaussian, `5×5` median) and `3×3` Laplacian-style sharpening. |
| [`modules/edge_detection.py`](modules/edge_detection.py) | `sobel`, `prewitt`, `canny` | First-derivative gradient magnitudes and Gaussian-smoothed Canny hysteresis (`60, 150`). |
| [`modules/segmentation.py`](modules/segmentation.py) | `binary_threshold`, `otsu_threshold`, `adaptive_threshold` | Clamped global thresholding (`[0, 255]`), Otsu inverse binarization, and Gaussian adaptive thresholding. |
| [`modules/morphology.py`](modules/morphology.py) | `erode`, `dilate`, `opening`, `closing` | `3×3` rectangular kernel morphological operations for noise removal and stroke repair. |
| [`modules/color_processing.py`](modules/color_processing.py) | `to_grayscale`, `show_red_channel`, `show_green_channel`, `show_blue_channel`, `hsv_visualization`, `paper_color_mask` | BGR channel isolation, HSV color-space visualization, and warm parchment HSV range masking. |

---

## Getting Started

### Prerequisites
- Python 3.10 or higher (tested on Python 3.13.7)
- `tkinter` (included with standard Python on Windows/macOS)

### Installation

```bash
git clone https://github.com/sourlycheee/ManuscriptX.git
cd ManuscriptX

python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

### Quick Usage Tips
- **Upload Document:** Load `.png`, `.jpg`, `.jpeg`, `.bmp`, or `.tif`/`.tiff` files.
- **Parameter Field:**
  - *Gamma Transformation:* try `0.7`, `1.0`, or `1.5`.
  - *Image Zooming:* try `1.5` to enlarge or `0.7` to reduce (clamped to `[0.1, 10.0]`).
  - *Binary Thresholding:* try values between `80` and `200` (clamped to `[0, 255]`).
- **Auto Restore:** Provides a conservative baseline binarization; fine-tune individual operations as needed for specific manuscripts.
- **Reset & Save Result:** Revert to the original image at any time or export to `outputs/`.

---

## Documentation

- Full Capstone Project Report: [`ManuscriptX_Project_Report.pdf`](ManuscriptX_Project_Report.pdf)
- Quick Start Notes: [`README.txt`](README.txt)

---

## Author & Academic Context

- **Author:** Aashna Singh (`24BCON0159`)
- **Course:** Digital Image Processing — B.Tech CSE (AI & Data Science), Section DA, 3rd Year / 5th Semester
- **Faculty Guide:** Dr. Bhavna Sharma
- **Institution:** JECRC University, Jaipur

## License

This project is licensed under the [MIT License](LICENSE).
