# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 14:10:01 2024

@author: student_pl
"""

import cv2
obraz = cv2.imread('kwiaty.bmp')
(h, w, d) = obraz.shape
(B, G, R) = obraz[300, 200]
print('szerokosc={}, wysokosc={}, glebokosc={}'.format(w, h, d))
print('R={}, G={}, B={}'.format(R, G, B))
cv2.imshow('Obraz kolorowy', obraz)
cv2.waitKey(0)
cv2.destroyAllWindows()
niebieski = obraz.copy()
niebieski[:, :, 1] = 0
niebieski[:, :, 2] = 0
cv2.imshow('Skladowa niebieska', niebieski)
cv2.waitKey(0)
cv2.destroyAllWindows()
szary = cv2.cvtColor(obraz, cv2.COLOR_BGR2GRAY)
cv2.imshow('Obraz szary', szary)
cv2.waitKey(0)
cv2.destroyAllWindows()