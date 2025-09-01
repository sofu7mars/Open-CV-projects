#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 16:29:29 2024

@author: vladyslav
"""

import cv2
from matplotlib import pyplot as plt
obraz = cv2.imread('kanion.bmp', 0)
obraz_poprawiony = cv2.normalize(obraz, None, 0, 255, cv2.NORM_MINMAX)
cv2.imshow('Obraz po normalizacji histogramu', obraz_poprawiony)
cv2.waitKey(0)
cv2.destroyAllWindows()
plt.hist(obraz_poprawiony.ravel(), 256, [0, 256])
plt.show()