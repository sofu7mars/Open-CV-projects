# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 13:57:53 2024

@author: student_pl
"""

import cv2
obraz = cv2.imread('kwiaty.bmp')
cv2.imshow('Obraz kolorowy', obraz)
cv2.waitKey(0)
niebieski = obraz.copy()
niebieski[:, :, 1] = 0
niebieski[:, :, 2] = 0
cv2.imshow('Skladowa niebieska', niebieski)
cv2.waitKey(0)
czerwony = obraz.copy()
czerwony[:, :, 0] = 0
czerwony[:, :, 1] = 0
cv2.imshow('Skladowa czerwona', czerwony)
cv2.waitKey(0)
zielony = obraz.copy()
zielony[:, :, 0] = 0
zielony[:, :, 2] = 0
cv2.imshow('Skladowa zielona', zielony)
cv2.waitKey(0)
cv2.destroyAllWindows()