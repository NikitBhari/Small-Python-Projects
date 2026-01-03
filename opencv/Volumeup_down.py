import cv2
from time import sleep
import pyautogui
import pygame
from cvzone.HandTrackingModule import HandDetector

cam=cv2.VideoCapture(0)
cam.set(3,1280)
cam.set(4,720)

x=0
distance1=0
detector=HandDetector(maxHands=1,detectionCon=0.7)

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
        thumb_x=lmList[4][0]
        thumb_y=lmList[4][1]
        middle_x=lmList[12][0]
        middle_y=lmList[12][1]

        x=distance1
        distance1=((index_x-thumb_x)**2+(index_y-thumb_y)**2)**(1/2)
        # distance2=((middle_x-thumb_x)**2+(middle_y-thumb_y)**2)**(1/2)
        print("distance1=",distance1) #17,200
        # print("distance2=",distance2)  #14,150
        
        try:
            if distance1<x:
                    pyautogui.press("volumedown")
                    print("volume-down")
                    sleep(0.001)

            if distance1>x:
                    pyautogui.press("volumeup")
                    print("volume-up")
                    sleep(0.001)
                    
        except :
            print("some error")


    
    except:
        print("can't Find")
    

    cv2.imshow("Image", img)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

            

