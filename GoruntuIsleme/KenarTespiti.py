import cv2

#img = cv2.imread("images/messi.jpg")             #Renkli Resim
img = cv2.imread("images/cameraman.png")

edges = cv2.Canny(img, 50, 150)
print(edges)

cv2.imshow("resim1", img)
cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
