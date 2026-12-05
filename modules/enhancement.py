import cv2
import numpy as np

def histogram_equalization(image):
    if image.ndim == 2:
        return cv2.equalizeHist(image)
    ycrcb = cv2.cvtColor(image, cv2.COLOR_BGR2YCrCb)
    ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
    return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)

def auto_contrast(image):
    if image.ndim == 2:
        return cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)
    channels = cv2.split(image)
    return cv2.merge([cv2.normalize(c, None, 0, 255, cv2.NORM_MINMAX) for c in channels])

def grayscale(image):
    if image.ndim == 2:
        return image.copy()
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
