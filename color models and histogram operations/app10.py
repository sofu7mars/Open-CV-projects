# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:25:08 2024

@author: student_pl
"""

import cv2
obraz = cv2.imread('lawenda.bmp', 0)
cv2.imshow('Lawenda', obraz)
histogram = cv2.calcHist([obraz], [0], None, [256], [0, 256])
cv2.waitKey(0)
cv2.destroyAllWindows()