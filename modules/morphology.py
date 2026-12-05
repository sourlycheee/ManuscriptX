import cv2
import numpy as np

def _kernel(size=3):
    size = max(3, int(size))
    if size % 2 == 0:
        size += 1
    return cv2.getStructuringElement(cv2.MORPH_RECT, (size, size))

def erode(image):
    return cv2.erode(image, _kernel(3), iterations=1)

def dilate(image):
    return cv2.dilate(image, _kernel(3), iterations=1)

def opening(image):
    return cv2.morphologyEx(image, cv2.MORPH_OPEN, _kernel(3))

def closing(image):
    return cv2.morphologyEx(image, cv2.MORPH_CLOSE, _kernel(3))
