# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:37:17 2024

@author: student_pl
"""

import cv2
import numpy as np
from matplotlib import pyplot as plt
obraz = cv2.imread('kanion.bmp', 0)
cv2.imshow('Obraz oryginalny', obraz)
cv2.waitKey(0)
cv2.destroyAllWindows()
histogram, przedzialy = np.histogram(obraz.ravel(), 256, [0, 256])
hist_skum = histogram.cumsum()
hist_skum_znormalizowany = hist_skum * histogram.max() / hist_skum.max()
plt.plot(hist_skum_znormalizowany, color = 'r', linewidth = 3)
plt.hist(obraz.ravel(), 256, [0, 256], color = 'b')
plt.xlim([0, 256])
plt.legend(('Histogram skumulowany', 'Histogram'), loc = 'upper left')
plt.show()