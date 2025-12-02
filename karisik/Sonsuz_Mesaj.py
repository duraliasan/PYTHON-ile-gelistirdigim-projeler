import pyautogui
import time


def mesaj():
    pyautogui.write("R")
    #pyautogui.press('enter')


sayac = int(input("Kac Mesaj Yollayalim? :) "))
time.sleep(10)
for _ in range(sayac):
    mesaj()
    time.sleep(0)
