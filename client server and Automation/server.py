import socket
import threading
import pyautogui
from time import sleep


def handle_client(client_socket):
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            message = data.decode('utf-8').strip()  # Decode incoming message
            print(f"Received from client: {message}")

            if len(message)>2:
                pyautogui.press("winleft")
                sleep(0.01)
                pyautogui.write("edge")
                sleep(0.1)
                pyautogui.press('enter')
                sleep(0.01)
                pyautogui.hotkey("ctrl","t")
                sleep(0.1)
                pyautogui.write(f"{message}")
                sleep(0.1)
                pyautogui.press("enter")
                print("Did everything ")

            # Echo the message back to the client (optional)
            response = f"Server received: {message}"
            client_socket.sendall(response.encode('utf-8'))

    except ConnectionResetError:
        print("Client disconnected")
    finally:
        client_socket.close()



server_socket = socket.socket()
server_socket.bind(('192.168.129.91', 8080))  # Bind to all interfaces on port 8080
server_socket.listen(1)
print("Server listening on port 8080")

while True:
    client_socket, addr = server_socket.accept()
    print(f"Accepted connection from {addr}")
    
    # Start a new thread to handle the client
    client_handler = threading.Thread(target=handle_client, args=(client_socket,))
    client_handler.start()





  
