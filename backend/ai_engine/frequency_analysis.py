import numpy as np
import cv2

def high_pass_filter(path):
    img = cv2.imread(path, 0)
    f = np.fft.fft2(img)
    fshift = np.fft.fftshift(f)

    rows, cols = img.shape
    crow, ccol = rows//2 , cols//2

    fshift[crow-30:crow+30, ccol-30:ccol+30] = 0

    img_back = np.fft.ifft2(np.fft.ifftshift(fshift))
    img_back = np.abs(img_back)

    return img_back
