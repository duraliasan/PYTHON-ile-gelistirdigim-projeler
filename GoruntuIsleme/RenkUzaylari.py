import cv2
import matplotlib.pyplot as plt

img = cv2.imread("images/messi.jpg")             #Renkli Resim
#img = cv2.imread("images/cameraman.png")          #Siyah-Beyaz

cv2.imshow("resim1", img)

imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
imgHsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

plt.subplot(131), plt.show(img, "gray"), plt.title("resim1")
plt.subplot(132), plt.show(img, "gray"), plt.title("Gray")
plt.subplot(133), plt.show(img, "gray"), plt.title("HSV")
plt.show()

