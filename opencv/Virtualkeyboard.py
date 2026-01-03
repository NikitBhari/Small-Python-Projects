
import cv2
from cvzone.HandTrackingModule import HandDetector
import time
import pyautogui

# Initialize webcam
cap = cv2.VideoCapture(0)
cap.set(3, 1280)  # Set width
cap.set(4, 720)   # Set height

# Initialize hand detector with a detection confidence threshold
detector = HandDetector(detectionCon=0.8)

# Define the keys and their positions
keys = [["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L", " "],
        ["Z", "X", "C", "V", "B", "N", "M", "BS", ".", ";"]]

# Button class to create keyboard buttons
class Button():
    def __init__(self, pos, text, size=[80, 80]):
        self.pos = pos
        self.text = text
        self.size = size

# Function to draw all buttons on the screen
def drawAll(img, buttonList):
    for button in buttonList:
        x, y = button.pos
        w, h = button.size
        cv2.rectangle(img, button.pos, (x + w, y + h), (255, 0, 255), cv2.FILLED)
        cv2.putText(img, button.text, (x + 20, y + 67), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)
    return img

# Create button objects for each key
buttonList = []
for i in range(len(keys)):
    for j, key in enumerate(keys[i]):
        buttonList.append(Button([100 * j + 85, 100 * i + 85], key))

texts1=""
# Main loop
while True:
    success, img = cap.read()
    if not success:
        print("Failed to capture image")
        break

    # Flip the image horizontally
    img = cv2.flip(img, 1)
    
    # Detect hands
    hands, img = detector.findHands(img)
    lmList = None
    if hands:
        # print("Hands detected:", hands)
        # Check if 'lmList' key exists in the first hand detected
        if 'lmList' in hands[0]:
            lmList = hands[0]['lmList']
        else:
            print("No landmarks found in the detected hands")

    # Draw all buttons
    img = drawAll(img, buttonList)
    

    
    # Check if finger is over any button
    if lmList:
        for button in buttonList:
            x, y = button.pos
            w, h = button.size
            if x < lmList[8][0] < x + w and y < lmList[8][1] < y + h:
                cv2.rectangle(img, button.pos, (x + w, y + h), (30,0, 50), cv2.FILLED)
                cv2.putText(img, button.text, (x + 20, y + 67), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)
            
                try:
                    distance=((lmList[8][0]-lmList[4][0])**(2)+(lmList[8][1]-lmList[4][1])**(2))**(1/2)
                    print(distance)
                    if distance < 50:
                        cv2.rectangle(img, button.pos, (x + w, y + h), (255, 0, 0), cv2.FILLED)
                        cv2.putText(img, button.text, (x + 20, y + 67), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)
                        if button.text=="BS":
                            pyautogui.press("backspace")
                            texts1 = texts1[:-1]
                            print(texts1)
                            time.sleep(0.2)
                        else:
                            pyautogui.write(button.text)
                            texts1 = texts1+button.text
                            print(texts1)
                            time.sleep(0.2)

                except TypeError as e:
                    print("error",e)
                    


    cv2.rectangle(img, (50, 400), (700, 500), (130, 0, 150), cv2.FILLED)
    cv2.putText(img, texts1, (60, 450), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 255), 2)      

    # Display the image
    cv2.imshow("Image", img)
    
    # Exit if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
