#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 23 16:56:23 2024

@author: vladyslav
"""

import cv2
import numpy as np
czaple = cv2.imread('czaple.bmp')
rtg_pluc = cv2.imread('rtg_pluc.bmp')
rtg_zebow = cv2.imread('rtg_zebow.bmp')
usg = cv2.imread('usg_tarczycy.bmp')
cv2.destroyAllWindows()
czapleRGB = cv2.cvtColor(czaple, cv2.COLOR_BGR2RGB)
plucRGB = cv2.cvtColor(rtg_pluc, cv2.COLOR_BGR2RGB)
zebowRGB = cv2.cvtColor(rtg_zebow, cv2.COLOR_BGR2RGB)
usgRGB = cv2.cvtColor(usg, cv2.COLOR_BGR2RGB)
for i in range(3):
    czapleRGB[:, :, i] = cv2.equalizeHist(czapleRGB[:, :, i])
    plucRGB[:, :, i] = cv2.equalizeHist(plucRGB[:, :, i])
    zebowRGB[:, :, i] = cv2.equalizeHist(zebowRGB[:, :, i])
    usgRGB[:, :, i] = cv2.equalizeHist(usgRGB[:, :, i])
czaplepop = cv2.cvtColor(czapleRGB, cv2.COLOR_RGB2BGR)
plucpop = cv2.cvtColor(plucRGB, cv2.COLOR_RGB2BGR)
zebowpop = cv2.cvtColor(zebowRGB, cv2.COLOR_RGB2BGR)
usgpop = cv2.cvtColor(usgRGB, cv2.COLOR_RGB2BGR)
czaplenorm = cv2.normalize(czaple, None, 0, 255, cv2.NORM_MINMAX)
plucnorm = cv2.normalize(rtg_pluc, None, 0, 255, cv2.NORM_MINMAX)
zebownorm = cv2.normalize(rtg_zebow, None, 0, 255, cv2.NORM_MINMAX)
usgnorm = cv2.normalize(usg, None, 0, 255, cv2.NORM_MINMAX)
cv2.namedWindow('czaple | czaple equalize | czaple normalize', cv2.WINDOW_NORMAL)
cv2.imshow('czaple | czaple equalize | czaple normalize', np.hstack((czaple, czaplepop, czaplenorm)))
cv2.namedWindow('rtg pluc | rtg pluc equalize | rtg pluc normalize', cv2.WINDOW_NORMAL)
cv2.imshow('rtg pluc | rtg pluc equalize | rtg pluc normalize', np.hstack((rtg_pluc, plucpop, plucnorm)))
cv2.namedWindow('rtg zebow | rtg zebow | rtg zebow normalize', cv2.WINDOW_NORMAL)
cv2.imshow('rtg zebow | rtg zebow | rtg zebow normalize', np.hstack((rtg_zebow, zebowpop, zebownorm)))
cv2.namedWindow('usg tarczycy | usg tarczycy | usg tarczycy normalize', cv2.WINDOW_NORMAL)
cv2.imshow('usg tarczycy | usg tarczycy | usg tarczycy normalize', np.hstack((usg, usgpop, usgnorm)))
cv2.waitKey(0)
cv2.destroyAllWindows()