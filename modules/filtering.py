import cv2
import numpy as np

def mean_filter(image):
    return cv2.blur(image, (3, 3))

def gaussian_filter(image):
    return cv2.GaussianBlur(image, (5, 5), 0)

def median_filter(image):
    # MedianBlur requires an odd kernel size and supports common 8-bit images.
    return cv2.medianBlur(image, 5)

def sharpen(image):
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
    return cv2.filter2D(image, -1, kernel)
