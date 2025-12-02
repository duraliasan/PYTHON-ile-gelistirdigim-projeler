import cv2

img = cv2.imread("images/messi.jpg")             #Renkli Resim
#img = cv2.imread("images/cameraman.png")          #Siyah-Beyaz

imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

res, imgThreshold = cv2.threshold(img, 125, 255, cv2.THRESH_BINARY)

cntrs, res = cv2.findContours(imgThreshold, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

print(len(cntrs))

#Geometrik
print(cntrs[1])
cv2.drawContours(img, cntrs, -1, (0, 0, 255), 2)

#Alan ve Cevre
cntr = cntrs[1]
mmnts = cv2.moments(cntr)
print(mmnts)
area = mmnts["m00"]
print("Area = ", area)

area = cv2.contourArea(cntr)
print("Area = ", area)

cevre = cv2.arcLength(cntr, True)
print("Perimeter = ", cevre)

centerX = int(mmnts["m10"] / mmnts["m00"])
centerY = int(mmnts["m01"] / mmnts["m00"])
cv2.circle(img, (centerX, centerY), 3, (0, 255, 0), -1)


cv2.imshow("Image-Thresh", imgThreshold)
cv2.waitKey(0)
cv2.destroyAllWindows()

