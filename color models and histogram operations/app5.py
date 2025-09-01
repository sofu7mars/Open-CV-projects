# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 13:31:10 2024

@author: student_pl
"""
# w 800
# h 636
import cv2
obraz = cv2.imread('zwierzeta.bmp')
cv2.imshow('Zwierzeta', obraz)
#width, height = obraz.shape()
kopia=obraz.copy()
cv2.rectangle(kopia, (80, 50), (410, 600), (255, 0, 0), 2)
cv2.circle(kopia, (570, 350), 220, (0, 255, 0), 2)

cv2.putText(kopia, 'Pies', (80, 45), \
    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 4)
cv2.putText(kopia, 'Kot', (540, 120), \
        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 4)
cv2.imshow('Zwierzeta', kopia)
cv2.waitKey(0)
cv2.destroyAllWindows()
'''
kopia3 = kopia.copy()
#cv2.putText(kopia3, 'Moje ulubione jezioro', (20, 40), \
#cv2.FONT_HERSHEY_SIMPLEX, 1, (128, 0, 0), 4)
cv2.putText(kopia3, 'Moje ulubione jezioro', (20, 40), \
cv2.FONT_HERSHEY_SIMPLEX, 1, (128, 0, 0), 4)
cv2.imshow('Zwierzeta', kopia3)
cv2.waitKey(0)
cv2.destroyAllWindows()
'''