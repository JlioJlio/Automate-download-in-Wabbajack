import pyautogui
import time
import sys
import os
from datetime import datetime

# Clear terminal
os.system('cls' if os.name == 'nt' else 'clear')

# _print=print
# def print(*args, **kw):
#     _print("[%s]" % (datetime.now()),*args, **kw)

WAITING_TIME_SECONDS = 10

def locateButton(pngPath):
    try:
        buttonPos = pyautogui.locateCenterOnScreen(pngPath)
        return buttonPos
    except pyautogui.ImageNotFoundException:
        return None

def mousePos() -> str:
    x, y = pyautogui.position()
    positionStr = '(' + str(x).rjust(4) + ', ' + str(y).rjust(4) + ')'
    return positionStr

def wait(seconds):
    for _ in range(seconds):
        for dots in [".  ", ".. ", "..."]:
            sys.stdout.write(f"\r[DEBUG] Waiting{dots}")
            sys.stdout.flush()
            time.sleep(1/3)
    print("\r", end="")

def main():
    for i in range(3):
        sys.stdout.write(f"\r[DEBUG] Starting in " + str(3 - i) + " seconds...")
        sys.stdout.flush()
        time.sleep(1)
        print("\r", end="")
    
    print("[DEBUG] Script active! Press Ctrl + C in this terminal to stop.")
    try:
        while True:
            buttonPos = locateButton("button.png")
            if buttonPos:
                pyautogui.moveTo(buttonPos)
                pyautogui.click(buttonPos)
                print("[DEBUG] Click at " + mousePos() + "!")
            else:
                print("[DEBUG] Button not found!")
            
            pyautogui.moveTo(500, 500)
            wait(WAITING_TIME_SECONDS)

    except KeyboardInterrupt:
        print("\nScript stopped.")

main()

