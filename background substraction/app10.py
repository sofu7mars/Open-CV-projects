#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  4 15:41:25 2024

@author: vladyslav
"""

import cv2
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
cap = cv2.VideoCapture('teleexpress.avi')
smile_cascade = cv2.CascadeClassifier('haarcascade_smile.xml')

while (1):
    ret, frame = cap.read()
    if ret == True:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        for (x,y,w,h) in faces:
            cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]
            eyes = eye_cascade.detectMultiScale(roi_gray, 1.3, 5, 0, (20,20), (40,40))
            for (ex,ey,ew,eh) in eyes:
                cv2.rectangle(roi_color, (ex,ey), (ex+ew,ey+eh), (0,255,0), 2)
            smile = smile_cascade.detectMultiScale(roi_gray, 1.3, 5, 0, (20,20), (90,90))
            for (sx, sy, sw, sh) in smile:
                cv2.rectangle(roi_color, (sx,sy), (sx+sw,sy+sh), (203,192,255), 2)
        cv2.imshow('Ramka', frame)       
        k = cv2.waitKey(25) & 0xff
        if k == 27:
            break
        elif k == ord('s'):
            cv2.imwrite('Ramka1.png', frame)
    else:
        break
cap.release()
cv2.destroyAllWindows()
