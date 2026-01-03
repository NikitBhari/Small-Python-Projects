import subprocess
import json
import os

events = []
x_coord = 0
y_coord = 0

def get_touch_coordinates():
    global events
    global x_coord
    global y_coord

    adb_cmd = ['adb', 'shell', 'getevent', '-l']

    process = subprocess.Popen(adb_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    data = []

    while True:
        output = process.stdout.readline().decode('utf-8')

        # Example output line: /dev/input/event2: EV_ABS       ABS_MT_POSITION_X    000003e8
        if 'EV_ABS' in output:
            parts = output.strip().split()
            if len(parts) == 4 and parts[2] == 'ABS_MT_POSITION_X':
                x_coord = int(parts[3], 16)
            elif len(parts) == 4 and parts[2] == 'ABS_MT_POSITION_Y':
                y_coord = int(parts[3], 16)
                print(f"Touch coordinates: x={x_coord}, y={y_coord}")
                data.append({"x": x_coord, "y": y_coord})

                # Write the updated data to results.json
                with open("results.json", "w") as file:
                    json.dump(data, file, indent=4)

if __name__ == "__main__":
    get_touch_coordinates()
