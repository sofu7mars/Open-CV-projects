# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 12:57:11 2024

@author: student_pl
"""


import cv2
obraz = cv2.imread('jezioro.bmp')
cv2.imshow('Jezioro', obraz)
cv2.waitKey(0)
kopia = obraz.copy()
cv2.rectangle(kopia, (300, 250), (650, 450), (255, 0, 0), 3)
cv2.imshow('Prostokat', kopia)
cv2.waitKey(0)
cv2.destroyAllWindows()
kopia2 = kopia.copy()
cv2.circle(kopia2, (650, 500), 20, (0, 255, 0), -1)
cv2.imshow('Okrag', kopia2)
cv2.waitKey(0)
cv2.destroyAllWindows()
kopia3 = kopia2.copy()
cv2.line(kopia3, (293, 415), (663, 523), (0, 255, 255), 5)
cv2.imshow('Linia', kopia3)
cv2.waitKey(0)
cv2.destroyAllWindows()
kopia4 = kopia3.copy()
cv2.putText(kopia4, 'Moje ulubione jezioro', (20, 40), \
cv2.FONT_HERSHEY_SIMPLEX, 1, (128, 0, 0), 4)
cv2.imshow('Tekst na obrazie', kopia4)
cv2.waitKey(0)
cv2.destroyAllWindows()