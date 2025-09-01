# -*- coding: utf-8 -*-
"""
Created on Wed Dec  4 13:24:03 2024

@author: student_pl
"""

import cv2
import time

cap = cv2.VideoCapture('vtest.avi')
fgbg = cv2.createBackgroundSubtractorMOG2()
start_time = time.time()
while(1):
    ret, frame = cap.read()
    fgmask = fgbg.apply(frame)
    cv2.imshow('Ramka', fgmask)
    elapsed_time = time.time() - start_time

    k = cv2.waitKey(60) & 0xff
    if k == 27:
        break
    elif k == ord('s')or elapsed_time > 10:
        cv2.imwrite('2Ramka.png', frame)
        cv2.imwrite('2Obiekty.png', fgmask)
cap.release()
cv2.destroyAllWindows()
