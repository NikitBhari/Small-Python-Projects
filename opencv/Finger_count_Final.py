import cv2  # OpenCV: used for computer vision tasks like reading camera input and displaying video
import mediapipe as mp  # MediaPipe: used for hand tracking, face detection, etc.
import socket  # Used to send data over the network

# Specify the IP address and port of the ESP32 device we want to communicate with
esp_ip = '192.168.137.183'
esp_port = 80  # The port number where the ESP32 is listening for connections

# MediaPipe Hands: We'll use this to detect hands and their landmarks (key points like fingertips)
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils  # Used to draw hand landmarks on the video

# Set the camera resolution (size of the video frame)
width = 600
height = 420

# Open a connection to the webcam (0 usually refers to the default camera)
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
# Set the width and height of the camera frame
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
# Set the frames per second (FPS) to 30 (smoother video)
cam.set(cv2.CAP_PROP_FPS, 30)
# Set the video format to MJPG (Motion JPEG), which is an efficient format for video
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

last_message = b"none"  # Keep track of the last message sent to avoid sending the same message repeatedly

# Open a TCP (data transmission) connection to the ESP32
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((esp_ip, esp_port))  # Connect to the ESP32 using its IP and port

    last_message = b"none"  # Initialize last message as "none"

    # Set up the hand tracking module, limiting to detect a maximum of one hand at a time
    with mp_hands.Hands(min_detection_confidence=0.5,  # Confidence for hand detection
                        min_tracking_confidence=0.5,  # Confidence for tracking detected hand
                        max_num_hands=1) as hands:  # Detect only one hand at a time
        while cam.isOpened():  # Keep running while the camera is open
            ret, frame = cam.read()  # Capture a single frame from the camera
            if not ret:  # If we couldn't read a frame (camera error), break out of the loop
                break

            # Convert the frame to RGB (MediaPipe expects RGB format, but OpenCV gives BGR)
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Process the frame to detect hand landmarks (key points on the hand)
            results = hands.process(frame_rgb)

            finger_count = 0  # We'll count how many fingers are extended

            # Check if any hand landmarks (points on the hand) were detected
            if results.multi_hand_landmarks:
                # Loop through the detected hands (in this case, at most one hand)
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw the detected hand landmarks on the frame for visualization
                    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                    # Identify the tips (end points) of specific fingers: index, middle, ring, and pinky
                    finger_tips = [mp_hands.HandLandmark.INDEX_FINGER_TIP,
                                   mp_hands.HandLandmark.MIDDLE_FINGER_TIP,
                                   mp_hands.HandLandmark.RING_FINGER_TIP,
                                   mp_hands.HandLandmark.PINKY_TIP]
                    
                    # Check if each finger is extended by comparing the tip position with the lower part of the finger
                    for tip in finger_tips:
                        # If the y-coordinate of the fingertip is above (less than) the knuckle, it's extended
                        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
                            finger_count += 1

                    # Display the number of extended fingers on the screen
                    if 0 < finger_count <= 4:  # If the count is between 1 and 4 (inclusive)
                        # Display the finger count as text on the video frame
                        cv2.putText(frame, f"{finger_count}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
                        
                        # Decide what message to send to the ESP32 based on how many fingers are extended
                        message = b"none"
                        match finger_count:
                            case 1:  # If one finger is extended
                                message = b"one"
                                if message != last_message:  # Only send if the message is different from the last one
                                    s.sendall(message+b"\r")  # Send the message over the network
                                    last_message = message  # Update the last message to avoid duplication
                            case 2:  # If two fingers are extended
                                message = b"two"
                                if message != last_message:
                                    s.sendall(message+b"\r")
                                    last_message = message
                            case 3:  # If three fingers are extended
                                message = b"three"
                                if message != last_message:
                                    s.sendall(message+b"\r")
                                    last_message = message
                            case 4:  # If four fingers are extended
                                message = b"four"
                                if message != last_message:
                                    s.sendall(message+b"\r")
                                    last_message = message
                    else:
                        # If no valid finger count is detected (0 or more than 4), display "Invalid Gesture"
                        cv2.putText(frame, "Invalid Gesture", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
                        message = b"zero"  # Send "zero" to the ESP32 in this case
                        if message != last_message:
                            s.sendall(message)
                            last_message = message

            # Display the video with hand landmarks and finger count on the screen
            cv2.imshow('Finger Count', frame)
            
            # If the user presses the 'q' key, exit the loop
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

# Release the camera resource and close all OpenCV windows
cam.release()
cv2.destroyAllWindows()
