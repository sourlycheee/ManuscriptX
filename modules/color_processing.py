import cv2
import numpy as np

def to_grayscale(image):
    if image.ndim == 2:
        return image.copy()
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

def show_red_channel(image):
    if image.ndim == 2:
        return image.copy()
    b, g, r = cv2.split(image)
    return cv2.merge([np.zeros_like(b), np.zeros_like(g), r])

def show_green_channel(image):
    if image.ndim == 2:
        return image.copy()
    b, g, r = cv2.split(image)
    return cv2.merge([np.zeros_like(b), g, np.zeros_like(r)])

def show_blue_channel(image):
    if image.ndim == 2:
        return image.copy()
    b, g, r = cv2.split(image)
    return cv2.merge([b, np.zeros_like(g), np.zeros_like(r)])

def hsv_visualization(image):
    if image.ndim == 2:
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

def paper_color_mask(image):
    if image.ndim == 2:
        return image.copy()
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    # Broad warm-paper range; this is a visual aid, not a universal classifier.
    mask = cv2.inRange(hsv, np.array([5, 15, 70]), np.array([40, 255, 255]))
    return mask
