#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 15:55:58 2024

@author: vladyslav
"""

import cv2
import numpy as np
yuvImages = []
eqImages = []
images = []
names = ['mountain', 'forest']
images = [cv2.imread('mountains.png'), cv2.imread('forest.png')]
for image in images:
    yuvImage = cv2.cvtColor(image, cv2.COLOR_BGR2YUV)
    yuvImage[:, :, 0] = cv2.equalizeHist(yuvImage[:, :, 0])
    eqYImage = cv2.cvtColor(yuvImage, cv2.COLOR_YUV2BGR)
    yuvImages.append(eqYImage)
    rgbImage = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    for i in range(3):
        rgbImage[:, :, i] = cv2.equalizeHist(rgbImage[:, :, i])
    eqImage = cv2.cvtColor(rgbImage, cv2.COLOR_RGB2BGR)
    eqImages.append(eqImage)
for nr, name in zip(range(2), names):
    org = images[nr]
    yuv = yuvImages[nr]
    eq = eqImages[nr]
    cv2.namedWindow(f' {name} | {name} YUV | {name} RGB wyrownany', cv2.WINDOW_NORMAL)
    cv2.imshow(f' {name} | {name} YUV | {name} RGB wyrownany', np.hstack((org, yuv, eq)))
cv2.waitKey(0)
cv2.destroyAllWindows()