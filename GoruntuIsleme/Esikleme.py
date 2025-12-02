import cv2

#Siyah-Beyaz resimde daha iyi sonuc verir.

#img = cv2.imread("images/messi.jpg")             #Renkli Resim
img = cv2.imread("images/cameraman.png")
res, threshImg = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)

cv2.imshow("messi", img)
cv2.imshow("Thresh Image", threshImg)
cv2.waitKey(0)
cv2.destroyAllWindows()
