import subprocess
from time import sleep
import json

with open ("results.json","r") as f:
    data=json.load(f)

for i ,event in enumerate(data):
    x=event["x"]
    y=event["y"]
    subprocess.run(['adb', 'shell', 'input', 'tap', f'{x}',f'{y}'])
    sleep(0.3)

