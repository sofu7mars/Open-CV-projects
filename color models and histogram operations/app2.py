# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 12:57:11 2024

@author: student_pl
"""

import cv2
import cv2
obraz = cv2.imread('jezioro.bmp')
cv2.imshow('Jezioro', obraz)
cv2.waitKey(0)
kopia = obraz.copy()
cv2.rectangle(kopia, (300, 250), (650, 450), (255, 0, 0), 3)
cv2.imshow('Prostokat', kopia)
cv2.waitKey(0)
cv2.destroyAllWindows()
kopia2 = kopia.copy()
cv2.circle(kopia2, (650, 500), 20, (0, 255, 0), -1)
cv2.imshow('Okrag', kopia2)
cv2.waitKey(0)
cv2.destroyAllWindows()