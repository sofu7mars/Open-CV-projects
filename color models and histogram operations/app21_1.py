#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 16:56:23 2024

@author: vladyslav
"""


import cv2
import numpy as np
images = []
eqImages = []
normImages = []
rgbImages = []
names = ['czaple', 'rtg pluc', 'rtg zebow', 'usg tarczycy']
images = [cv2.imread('czaple.bmp'), cv2.imread('rtg_pluc.bmp'), cv2.imread('rtg_zebow.bmp'), cv2.imread('usg_tarczycy.bmp')]
for image in images:
    normImage = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)
    normImages.append(normImage)
    rgbImage = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)    
    for i in range(3):
        rgbImage[:, :, i] = cv2.equalizeHist(rgbImage[:, :, i])
    eqImage = cv2.cvtColor(rgbImage, cv2.COLOR_RGB2BGR)
    eqImages.append(eqImage)
for nr, name in enumerate(names):    
    org = images[nr]
    eq = eqImages[nr]
    norm = normImages[nr]
    cv2.namedWindow(f'{name} | {name} equalize | {name} normalize', cv2.WINDOW_NORMAL)
    cv2.imshow(f'{name} | {name} equalize | {name} normalize', np.hstack((org, eq, norm)))
cv2.waitKey(0)
cv2.destroyAllWindows()