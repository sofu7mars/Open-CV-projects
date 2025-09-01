# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 15:04:18 2024

@author: student_pl
"""

import cv2
import numpy as np
obraz = cv2.imread('mountains.png')
obraz_YUV = cv2.cvtColor(obraz, cv2.COLOR_BGR2YUV)
cv2.imshow('obraz', obraz_YUV)
cv2.waitKey(0)
obraz_YUV[:, :, 0] = cv2.equalizeHist(obraz_YUV[:, :, 0])
obraz_poprawiony = cv2.cvtColor(obraz_YUV, cv2.COLOR_YUV2BGR)
stos = np.hstack((obraz, obraz_poprawiony))
cv2.imshow('Obraz przed i po wyrownaniu histogramu', stos)
cv2.waitKey(0)
cv2.destroyAllWindows()