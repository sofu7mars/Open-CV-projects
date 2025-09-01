#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 16:34:44 2024

@author: vladyslav
"""

import cv2
import numpy as np
mountain = cv2.imread('mountains.png')
cv2.imshow('Mountain', mountain)
cv2.waitKey(0)
cv2.destroyAllWindows()
moun_RGB = cv2.cvtColor(mountain, cv2.COLOR_BGR2RGB)
for i in range(3):
    moun_RGB[:, :, i] = cv2.equalizeHist(moun_RGB[:, :, i])
moun_pop = cv2.cvtColor(moun_RGB, cv2.COLOR_RGB2BGR)
moun_norm = cv2.normalize(moun_RGB, None, 0, 255, cv2.NORM_MINMAX)
cv2.namedWindow('mountain | mountain RGB wyrownany | mountain normilized', cv2.WINDOW_NORMAL)
cv2.imshow('mountain | mountain RGB wyrownany | mountain normilized', np.hstack((mountain, moun_pop, moun_norm)))
cv2.waitKey(0)
cv2.destroyAllWindows()