import cv2
from time import sleep
import pyautogui
import pygame
from cvzone.HandTrackingModule import HandDetector

cam=cv2.VideoCapture(0)
cam.set(1003,1280)


detector=HandDetector(maxHands=1,detectionCon=0.5)

while True:
    success,img=cam.read()
    
    
    hands,img=detector.findHands(img)
    if hands:
        if "lmList" in hands[0]:
            lmList=hands[0]['lmList']
        else:
            print("No Landmark Found on detected hand")

    try:
        index_x=lmList[8][0]
        index_y=lmList[8][1]
        print(index_x,index_y)
        pyautogui.moveTo(index_x*1920/1280,index_y*1080/720)
        

    
    except:
        print("can't Find")
    

    cv2.imshow("Image", img)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

            






