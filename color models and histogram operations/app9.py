# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:13:13 2024

@author: student_pl
"""
import numpy as np
import cv2
arr = np.ones((256, 256), np.uint8)
for i in range(256):
        arr[:, i] = i
cv2.imshow('Tablica', arr)
cv2.waitKey(0)
cv2.destroyAllWindows()
