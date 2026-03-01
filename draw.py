import cv2
import numpy as np
import pyautogui
import time
import keyboard

pyautogui.FAILSAFE = True
time.sleep(5)
img = cv2.imread("tes1.jpg")
if img is None:
    print("Image not found!")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
h, w = gray.shape
scale = 300 / max(h, w)
gray = cv2.resize(gray, (int(w*scale), int(h*scale)))
edges = cv2.Canny(gray, 100, 200)
screen_w, screen_h = pyautogui.size()
start_x = screen_w // 4
start_y = screen_h // 4
draw_w, draw_h = gray.shape[1], gray.shape[0]

stop_drawing = False
def stop():
    global stop_drawing
    stop_drawing = True

keyboard.add_hotkey('q', stop)

for y in range(draw_h):
    if stop_drawing:
        break

    x = 0
    while x < draw_w:
        if stop_drawing:
            break

        if edges[y, x] != 0:
            start = x
            while x < draw_w and edges[y, x] != 0:
                x += 1
            end = x - 1

            pyautogui.moveTo(start_x + start, start_y + y)
            pyautogui.mouseDown()
            pyautogui.moveTo(start_x + end, start_y + y)
            pyautogui.mouseUp()
        x += 1