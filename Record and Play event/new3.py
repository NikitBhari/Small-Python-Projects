import subprocess
import json
import time

# Thresholds
LONG_PRESS_THRESHOLD = 1.0  # Seconds
SWIPE_THRESHOLD = 50  # Pixels

start_time = 0
start_x = 0
start_y = 0
end_time = 0
end_x = 0
end_y = 0
is_touching = False
# Function to get touch coordinates and detect gestures
def get_touch_coordinates():
    adb_cmd = ['adb', 'shell', 'getevent', '-lt']

    process = subprocess.Popen(adb_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    data = []

    global start_time
    global start_x
    global start_y
    global end_time
    global end_x
    global end_y
    global is_touching


    while True:
        output = process.stdout.readline().decode('utf-8')
        if not output:
            print("No output received. Breaking the loop.")
            break

        print(f"Output received: {output}")

        if 'ABS_MT_POSITION_X' in output or 'ABS_MT_POSITION_Y' in output or 'SYN_REPORT' in output:
            parts = output.strip().split()
            event_time = time.time()

            if 'ABS_MT_POSITION_X' in output:
                x_coord = int(parts[-1], 16)
                print(f"X coordinate: {x_coord}")
            elif 'ABS_MT_POSITION_Y' in output:
                y_coord = int(parts[-1], 16)
                print(f"Y Coordinate:{y_coord}")
            elif 'SYN_REPORT' in output:
                if is_touching:
                    end_time = event_time
                    end_x = x_coord
                    end_y = y_coord

                    # Determine if it was a swipe
                    if abs(end_x - start_x) > SWIPE_THRESHOLD or abs(end_y - start_y) > SWIPE_THRESHOLD:
                        print(f"Swipe detected from ({start_x}, {start_y}) to ({end_x}, {end_y})")
                        data.append({"type": "swipe", "start": {"x": start_x, "y": start_y}, "end": {"x": end_x, "y": end_y}})

                    # Determine if it was a long press
                    elif end_time - start_time > LONG_PRESS_THRESHOLD:
                        print(f"Long press detected at ({start_x}, {start_y}) for {end_time - start_time} seconds")
                        data.append({"type": "long_press", "position": {"x": start_x, "y": start_y}, "duration": end_time - start_time})

                    is_touching = False
                    start_time = 0
                    start_x = 0
                    start_y = 0
                    end_time = 0
                    end_x = 0
                    end_y = 0
                    
                else:
                    start_time = event_time
                    start_x = x_coord
                    start_y = y_coord
                    is_touching = True

        # Write the updated data to results.json
        with open("results.json", "w") as file:
            json.dump(data, file, indent=4)

if __name__ == "__main__":
    get_touch_coordinates()

