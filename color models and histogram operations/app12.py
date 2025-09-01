# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:29:39 2024

@author: student_pl
"""

import cv2
from matplotlib import pyplot as plt
obraz = cv2.imread('lawenda.bmp')
chan = cv2.split(obraz)
colors = ('b', 'g', 'r')
for chan, color in zip(chan, colors):
    histogram = cv2.calcHist([chan], [0], None, [256], [0, 256]) # hsitType='step'
    plt.plot(histogram, color=color)
plt.show()