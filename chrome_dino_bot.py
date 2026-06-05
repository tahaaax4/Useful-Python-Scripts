import pyautogui
import numpy as np
import mss
import time

time.sleep(5)

# Dino Nose Position
# Point(x=154, y=433)
x = 154
y = 433                 

# Dino Jump
monitor = {"left" : x + 50,
            "top" : y - 20,
            "width" : 50,
            "height" : 50
            }
# Obstacle Color
cactus_color = [172, 172, 172]

# ScreenShot 
with mss.mss() as sct:
    while True:
        
        # Using NumPy Array
        img = np.array(sct.grab(monitor))

        # Match The Color
        if np.any(np.all(img[:, :, :3] == cactus_color, axis=2)):
            pyautogui.press("space")
            print("Jump")