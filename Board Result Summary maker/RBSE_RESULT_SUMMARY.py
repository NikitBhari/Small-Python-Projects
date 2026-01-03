import pynput
from pynput.mouse import Listener as MouseListener
from pynput.keyboard import Listener as KeyboardListener, Key
import time 
import json
import customtkinter as Ctk
import pyautogui
from time import sleep
import pyperclip


events = []
start_time = time.time()
stop_flag = False
var=[]
Name_list=[]
Sub_list=[]
Total_list=[]
roll_list = list(range(1395167,1395179))


def record():
    global events, start_time, stop_flag
    
    # Update label text
    status_label.configure(text="Recording... Press ESC to stop.")
    
    # Function to capture mouse events
    def on_click(x, y, button, pressed):
        global stop_flag
        if stop_flag:
            return False
        events.append({
            'type': 'mouse_click',
            'x': round(x, 2),  # Increase precision of x
            'y': round(y, 2),  # Increase precision of y
            'button': str(button),
            'pressed': pressed,
            'time': time.time() - start_time
        })

    # Function to capture keyboard events
    def on_press(key):
        global stop_flag
        if stop_flag:
            return False
        events.append({
            'type': 'key_press',
            'key': str(key),
            'time': time.time() - start_time
        })

    def on_release(key):
        global stop_flag
        if key == Key.esc:
            stop_flag = True
            return False
        if stop_flag:
            return False
        events.append({
            'type': 'key_release',
            'key': str(key),
            'time': time.time() - start_time
        })

    # Start mouse and keyboard listeners
    mouse_listener = MouseListener(on_click=on_click)
    keyboard_listener = KeyboardListener(on_press=on_press, on_release=on_release)

    mouse_listener.start()
    keyboard_listener.start()

    # Join listeners to the main thread
    mouse_listener.join()
    keyboard_listener.join()

    # Save events to a file
    with open('events.json', 'w') as f:
        json.dump(events, f, indent=4)

    status_label.configure(text="Recording stopped and events saved to events.json")


def replay():
    global events
    with open('events.json', 'r') as f:
        events = json.load(f)
        
    # Update label text
    status_label.configure(text="Replaying events...")

    # Function to convert string representation of a key back to its string or character representation
    def str_to_key(s):
        if s.startswith('Key.'):
            return s.split('.')[1]
        return s.strip("'")

    # Function to convert pynput Button to pyautogui button string
    def button_to_string(button):
        if button == 'Button.left':
            return 'left'
        elif button == 'Button.right':
            return 'right'
        elif button == 'Button.middle':
            return 'middle'
        else:
            raise ValueError(f"Unsupported button: {button}")

    # Replay the events
    if events:
        start_time=events[0]["time"]
        time.sleep(start_time)
        for i,event in enumerate(events):
            if i > 0:
                time.sleep(event["time"]-events[i-1]["time"])
            try:
                if event["key"]=="Key.tab":
                    var.append(i)
                    break
            except Exception as e:
                print(e)
            try:
                if event['type'] == 'mouse_click':
                    x, y = event['x'], event['y']
                    button = button_to_string(event['button'])
                    if event['pressed']:
                        pyautogui.mouseDown(x, y, button=button)
                    else:
                        pyautogui.mouseUp(x, y, button=button)
                elif event['type'] == 'key_press':
                    key = str_to_key(event['key'])
                    pyautogui.keyDown(key)
                elif event['type'] == 'key_release':
                    key = str_to_key(event['key'])
                    pyautogui.keyUp(key)
                
            except Exception as e:
                print(e)

            for i ,event in enumerate(events):
                try:
                    if event["key"]=="Key.tab" and event["type"]=="key_press":
                        var.append(i)
                except Exception as e:
                    print(e)

        global roll_list
        for i in roll_list:
            pyautogui.moveTo(events[var[0]+2]["x"],events[var[0]+2]["y"])
            sleep(0.001)
            pyautogui.press("backspace",presses=12)
            sleep(0.01)
            pyautogui.write(str(i))
            sleep(0.001)
            pyautogui.press("enter")
            sleep(1.5)
            pyautogui.click(events[var[1]+2]["x"],events[var[1]+2]["y"])
            pyautogui.click(events[var[1]+2]["x"],events[var[1]+2]["y"])
            sleep(0.05)
            pyautogui.hotkey("ctrl", "c")
            sleep(0.01)
            try:
                Name_list.append(str(pyperclip.paste()))
            except:
                print("error in " + str(i))
                Name_list.append(i)
            sleep(0.1)
            pyautogui.click(events[var[1]+4]["x"],events[var[1]+4]["y"])
            pyautogui.click(events[var[1]+4]["x"],events[var[1]+4]["y"])
            sleep(0.01)
            pyautogui.hotkey("ctrl", "c")
            sleep(0.02)
            try:
                s=str(pyperclip.paste())
                text=''.join([char for char in s if char.isdigit()])
                Sub_list.append(float(text))
            except:
                print("error in " + str(i))
                Sub_list.append(i)
            sleep(0.01)
            pyautogui.click(events[var[1]+6]["x"],events[var[1]+6]["y"])
            pyautogui.click(events[var[1]+6]["x"],events[var[1]+6]["y"])
            sleep(0.01)
            pyautogui.hotkey("ctrl", "c")
            sleep(0.02)
            try:
                Total_list.append(float(pyperclip.paste()))
            except:
                print("error in " + str(i))
                Total_list.append(i)
    
            sleep(0.01)
            pyautogui.click(events[-2]["x"],events[-2]["y"])
            sleep(0.01)
    print(Name_list)    
    print(Total_list) 
    print(Sub_list) 
    status_label.configure(text="Replay completed.")


# Setting up the GUI using customtkinter
win = Ctk.CTk()
win.geometry("600x600")
win.title("Auto Mouse")

status_label = Ctk.CTkLabel(win, text="It Keeps Track of where you clicked and what you pressed", font=("Arial", 16), text_color="Black")
status_label.grid(row=0, column=0, padx=5, pady=5, columnspan=2, sticky="nsew")

record_button = Ctk.CTkButton(win, text="Start Recording", width=2, height=2, command=record, font=("Arial", 14))
record_button.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

replay_button = Ctk.CTkButton(win, text="Replay", width=2, height=2, command=replay, font=("Arial", 14))
replay_button.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

win.grid_columnconfigure(0, weight=1)
win.grid_columnconfigure(1, weight=1)
win.grid_rowconfigure(0, weight=1)
win.grid_rowconfigure(1, weight=1)

win.mainloop()


