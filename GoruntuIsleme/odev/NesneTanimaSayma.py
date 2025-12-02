# -*- coding: utf-8 -*-
import cv2
import numpy as np

# YOLOv3 modelini yükleme
net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
classes = []
with open("coco.names", "r") as f:
    classes = [line.strip() for line in f.readlines()]
layer_names = net.getLayerNames()
output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]

# Rastgele renkler oluşturma
colors = np.random.uniform(0, 255, size=(len(classes), 3))

# Görüntüyü yükleme
img = cv2.imread("image1.jpg")
img = cv2.resize(img, None, fx=0.8, fy=0.8)
height, width, channels = img.shape

# Nesne tanıma
blob = cv2.dnn.blobFromImage(img, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
net.setInput(blob)
outs = net.forward(output_layers)

# Nesne tespiti ve bilgilerin görüntüye aktarılması
class_ids = []
confidences = []
boxes = []

for out in outs:
    for detection in out:
        scores = detection[5:]
        class_id = np.argmax(scores)
        confidence = scores[class_id]

        # Güven değeri eşik değerinden büyükse
        if confidence > 0.5:
            # Nesne tespit edildiğinde
            center_x = int(detection[0] * width)
            center_y = int(detection[1] * height)
            w = int(detection[2] * width)
            h = int(detection[3] * height)

            # Dikdörtgen koordinatları
            x = int(center_x - w / 2)
            y = int(center_y - h / 2)

            # Kutuyu ve güven değerini saklama
            boxes.append([x, y, w, h])
            confidences.append(float(confidence))
            class_ids.append(class_id)

# Non-maximum suppression (NMS) kullanarak kutuların endekslerini alın
indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
print(indexes)
font = cv2.FONT_HERSHEY_PLAIN

# Her bir kutu için işlem yapma
for i in range(len(boxes)):
    if i in indexes:
        x, y, w, h = boxes[i]
        label = str(classes[class_ids[i]])
        color = colors[class_ids[i]]

        # Kutuyu çizme
        cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)

        # Etiketi ve güven değerini yazdırma
        cv2.putText(img, label, (x, y + 30), font, 3, color, 3)

# Sonuçları gösterme
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()


