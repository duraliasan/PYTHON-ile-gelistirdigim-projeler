import cv2

img = cv2.imread("images/messi.jpg")             #Renkli Resim
#img = cv2.imread("images/cameraman.png")          #Siyah-Beyaz

imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

res, imgThreshold = cv2.threshold(img, 125, 255, cv2.THRESH_BINARY)

cntrs, res = cv2.findContours(imgThreshold, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

cv2.waitKey(0)
cv2.destroyAllWindows()