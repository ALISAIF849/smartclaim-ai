import cv2
import numpy as np

def enhance_image(path):
    img = cv2.imread(path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (5,5), 0)
    equalized = cv2.equalizeHist(blur)

    return equalized
