# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:37:17 2024

@author: student_pl
"""
def rysujHistogram(obraz):
    histogram, przedzialy = np.histogram(obraz.ravel(), 256, [0, 256])
    hist_skum = histogram.cumsum()
    hist_skum_znormalizowany = hist_skum * histogram.max() / hist_skum.max()
    plt.plot(hist_skum_znormalizowany, color = 'r', linewidth = 3)
    plt.hist(obraz.ravel(), 256, [0, 256], color = 'b')
    plt.xlim([0, 256])
    plt.legend(('Histogram skumulowany', 'Histogram'), loc = 'upper left')
    plt.show()
    return hist_skum

import cv2
import numpy as np
from matplotlib import pyplot as plt
obraz = cv2.imread('kanion.bmp', 0)
cv2.imshow('Obraz oryginalny', obraz)
cv2.waitKey(0)
cv2.destroyAllWindows()
hist_skum = rysujHistogram(obraz)
hist_skum_m = np.ma.masked_equal(hist_skum, 0)
hist_skum_m = (hist_skum_m - hist_skum_m.min()) \
* 255 / (hist_skum_m.max() - hist_skum_m.min())
hist_skum = np.ma.filled(hist_skum_m, 0).astype('uint8')
obraz_poprawiony = hist_skum[obraz]
cv2.imshow('Obraz poprawiony', obraz_poprawiony)
cv2.waitKey(0)
cv2.destroyAllWindows()
rysujHistogram(obraz_poprawiony)