# -*- coding: utf-8 -*-
"""
Created on Wed Dec  4 14:10:05 2024

@author: student_pl
"""

import cv2
import time


cap = cv2.VideoCapture('vtest.avi')  


fgbg_MOG = cv2.bgsegm.createBackgroundSubtractorMOG()
fgbg_MOG2 = cv2.createBackgroundSubtractorMOG2()
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
fgbg_GMG = cv2.bgsegm.createBackgroundSubtractorGMG()

start_time = time.time()

while True:
    ret, frame = cap.read()  
    if not ret:
        break

    
    fgmask_MOG = fgbg_MOG.apply(frame)
 
    fgmask_MOG2 = fgbg_MOG2.apply(frame)
    #
    fgmask_GMG = fgbg_GMG.apply(frame)
    fgmask_GMG = cv2.morphologyEx(fgmask_GMG, cv2.MORPH_OPEN, kernel)  


    cv2.imshow('MOG', fgmask_MOG)
    cv2.imshow('MOG2', fgmask_MOG2)
    cv2.imshow('GMG', fgmask_GMG)

    elapsed_time = time.time() - start_time
    k = cv2.waitKey(60) & 0xff

    if k == 27:
        break
 
    if k == ord('s'):
       
        cv2.imwrite('MOG_Ramka.png', frame)
        cv2.imwrite('MOG_Obiekty.png', fgmask_MOG)
        

        cv2.imwrite('MOG2_Ramka.png', frame)
        cv2.imwrite('MOG2_Obiekty.png', fgmask_MOG2)
        
      
        cv2.imwrite('GMG_Ramka.png', frame)
        cv2.imwrite('GMG_Obiekty.png', fgmask_GMG)
        
      
        start_time = time.time()


cap.release()
cv2.destroyAllWindows()