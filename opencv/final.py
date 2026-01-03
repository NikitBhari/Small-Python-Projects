import cv2
from time import sleep
from cvzone.HandTrackingModule import HandDetector
import requests

ESP32_URL = "http://192.168.4.1" 

# Set up the camera
cam = cv2.VideoCapture(0)
cam.set(3, 680)  # Set width
cam.set(4, 420)   # Set height

# Initialize hand detector
detector = HandDetector(maxHands=1, detectionCon=0.7)

# Function to send command to ESP32
def send_command_to_esp(command):
    url=f"{ESP32_URL}/{command}"
    try:
        response=requests.get(url,timeout=0.01)
        if response.status_code==200:
            print(f"Command {command} sent successfuly")
            return
        else:
            print(f"Failed to send command {command}: {response.status_code}")  
            return      
        # requests.get(f"{ESP32_URL}/{command}")
    # except requests.RequestException as e:
    #     print(f"Failed to send command: {e}")
    except requests.exceptions.Timeout:
        print(f"Timeout occurred while sending command {command}")
        return
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")
        return

# Main loop
while True:
    success, img = cam.read()
    if not success:
        print("Failed to capture image")
        break

    hands, img = detector.findHands(img)
    if hands:
        lmList = hands[0].get('lmList', None)
        if lmList:
            try:
                # Count the number of fingers extended
                fingers = [lmList[i][1] < lmList[i - 1][1] for i in range(4, 21, 4)]
                num_fingers = fingers.count(True)
                
                # Send commands based on the number of fingers
                command = {
                    1: "forward",
                    2: "backward",
                    3: "left",
                    4: "right",
                    5: "stop"
                }.get(num_fingers, None)

                if command:
                    send_command_to_esp(command)
                    print(f"Command {command} based on {num_fingers} fingers")

            except Exception as e:
                print(f"Error processing landmarks: {e}")

    else:
        print("No hands detected")

    # Display the image
    cv2.imshow("Image", img)

    # Break loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up
cam.release()
cv2.destroyAllWindows()
