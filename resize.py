import cv2
img = cv2.imread("image.jpg")
cv2.imwrite("resized.jpg", cv2.resize(img, (300, 300)))
