import subprocess
from time import sleep

def lock_device():
    
    subprocess.run(['adb', 'shell', 'input', 'keyevent', 'KEYCODE_POWER'])
    sleep(0.9)
    subprocess.run(['adb', 'shell', 'input', 'swipe', '500', '1500', '500', '500', '300'])
    sleep(0.01)
    subprocess.run(['adb', 'shell', 'input', 'text', '3'])
    sleep(0.001)
    subprocess.run(['adb', 'shell', 'input', 'text', '3'])
    sleep(0.001)
    subprocess.run(['adb', 'shell', 'input', 'keyevent', 'KEYCODE_1'])
    sleep(0.001)
    subprocess.run(['adb', 'shell', 'input', 'keyevent', 'KEYCODE_0'])
    sleep(0.001)
    subprocess.run(['adb', 'shell', 'input', 'keyevent', 'KEYCODE_2'])
    sleep(0.001)
    subprocess.run(['adb', 'shell', 'input', 'keyevent', 'KEYCODE_2'])
    sleep(0.001)
    sleep(0.001)
    subprocess.run(['adb', 'shell', 'input', 'keyevent', 'KEYCODE_ENTER'])

if __name__ == "__main__":
    lock_device()
    print("Device unlocked.")
