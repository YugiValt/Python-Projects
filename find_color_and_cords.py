import time
import keyboard
import pyautogui

r = input('add your 1st rgb number: ')
g = input('add your 2nd rgb number: ')
b = input('add your 3rd rgb number: ')

TARGET_COLOR = (r, g, b)

print("Watching mouse... (Esc to quit).")

while not keyboard.is_pressed("esc"):
    x, y = pyautogui.position()
    color = pyautogui.pixel(x, y)

    if color == TARGET_COLOR:
        print(f"Found color ! Coords: ({x}, {y}) | RGB: {color}")
        time.sleep(0.3)

    time.sleep(0.02)