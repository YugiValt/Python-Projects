import time
import keyboard
import pyautogui


def capture_point(label):
    print(f"Hover over the {label} corner and press C...")
    while True:
        if keyboard.is_pressed("c"):
            pos = pyautogui.position()
            while keyboard.is_pressed("c"):
                time.sleep(0.01)
            print(f"{label}: ({pos.x}, {pos.y})")
            return pos
        if keyboard.is_pressed("esc"):
            raise SystemExit("Cancelled.")
        time.sleep(0.01)


p1 = capture_point("top-left")
p2 = capture_point("bottom-right")

left = min(p1.x, p2.x)
top = min(p1.y, p2.y)
width = abs(p2.x - p1.x)
height = abs(p2.y - p1.y)

print(f"\nWidth  = {width}")
print(f"Height = {height}")
print(f"Region = ({left}, {top}, {width}, {height})")