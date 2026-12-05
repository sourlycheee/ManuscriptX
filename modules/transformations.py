import cv2
import numpy as np

def negative(image):
    return 255 - image

def log_transform(image):
    arr = image.astype(np.float32)
    c = 255.0 / np.log1p(255.0)
    return np.clip(c * np.log1p(arr), 0, 255).astype(np.uint8)

def gamma_transform(image, gamma=1.0):
    gamma = max(0.05, float(gamma))
    table = np.array([((i / 255.0) ** (1.0 / gamma)) * 255
                      for i in range(256)]).clip(0, 255).astype(np.uint8)
    return cv2.LUT(image, table)

def zoom_image(image, factor=1.5):
    factor = max(0.1, min(10.0, float(factor)))
    h, w = image.shape[:2]
    new_w, new_h = max(1, int(w * factor)), max(1, int(h * factor))
    interpolation = cv2.INTER_CUBIC if factor >= 1 else cv2.INTER_AREA
    return cv2.resize(image, (new_w, new_h), interpolation=interpolation)
