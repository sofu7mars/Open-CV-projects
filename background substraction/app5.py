# -*- coding: utf-8 -*-
"""
Created on Wed Dec  4 13:39:48 2024

@author: student_pl
"""

import cv2
import time
cap = cv2.VideoCapture('vtest.avi')
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3))
fgbg = cv2.bgsegm.createBackgroundSubtractorGMG()
start_time = time.time()

while(1):
    ret, frame = cap.read()
    fgmask = fgbg.apply(frame)
    fgmask = cv2.morphologyEx(fgmask, cv2.MORPH_OPEN, kernel)
    cv2.imshow('Ramka', fgmask)
    elapsed_time = time.time() - start_time

    k = cv2.waitKey(60) & 0xff
    if k == 27:
        break
    elif k == ord('s') or elapsed_time > 10:
            cv2.imwrite('3Ramka.png', frame)
            cv2.imwrite('3Obiekty.png', fgmask)
cap.release()
cv2.destroyAllWindows()