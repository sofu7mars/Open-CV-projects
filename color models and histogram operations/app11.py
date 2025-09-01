#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 24 08:10:50 2024

@author: vladyslav
"""

import cv2
from matplotlib import pyplot as plt
obraz = cv2.imread('lawenda.bmp', 0)
plt.hist(obraz.ravel(), 256, [0, 256])
plt.show()