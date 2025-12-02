import cv2
import numpy

movie = cv2.VideoCapture("video yolu")

while True:
    res, frame = movie.read()

    if not res:
        break

    frameHSV = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    low_limit = numpy.array([0, 0, 240])
    up_limit = numpy.array([255, 15, 255])
    frameMask = cv2.inRange(frameHSV, low_limit, up_limit)
    frameResult = cv2.bitwise_and(frame, frame, mask=frameMask)


    cv2.imshow("Kopek", frame)
    cv2.imshow("Masked", frameResult)

    if cv2.waitKey(5) & 0xFF == ord("q"):
        break


movie.release()
cv2.destroyAllWindows()