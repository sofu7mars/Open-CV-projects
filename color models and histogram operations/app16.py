# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 15:00:58 2024

@author: student_pl
"""

import cv2
import numpy as np
obraz = cv2.imread('kanion.bmp', 0)
obraz_poprawiony = cv2.equalizeHist(obraz)
stos = np.hstack((obraz, obraz_poprawiony))
cv2.imshow('Obraz przed i po wyrownaniu histogramu', stos)
cv2.waitKey(0)
cv2.destroyAllWindows()