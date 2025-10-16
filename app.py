import cv2
import numpy as np

image = cv2.imread('sample.jpg')

image = cv2.resize(image, (600, 400))

cv2.rectangle(image, (50, 50), (250, 200), (0, 255, 0), 3)

cv2.circle(image, (400, 150), 50, (255, 0, 0), 3)

cv2.line(image, (100, 300), (500, 300), (0, 0, 255), 2)

cv2.putText(image, 'Rectangle', (50, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
cv2.putText(image, 'Circle', (370, 230),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
cv2.putText(image, 'Line', (250, 290),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

point1 = (50, 50)
point2 = (250, 200)

cv2.circle(image, point1, 5, (0, 0, 0), -1)
cv2.circle(image, point2, 5, (0, 0, 0), -1)

distance = int(np.sqrt((point2[0] - point1[0]) ** 2 + (point2[1] - point1[1]) ** 2))
text = f'Distance: {distance}px'
cv2.putText(image, text, (50, 230),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)

cv2.imshow('Annotated Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
