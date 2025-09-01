# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:29:39 2024

@author: student_pl
"""

import cv2
from matplotlib import pyplot as plt
obraz = cv2.imread('lawenda.bmp')
colors = ('b', 'g', 'r')
for i, color in zip(range(3), colors):
    plt.hist(obraz[:,:,i].ravel(), 256, [0, 256], histtype='step', color=color, linewidth=2)
plt.ylabel('Liczba pikseli')
plt.xlabel('Intensywność')
plt.show()