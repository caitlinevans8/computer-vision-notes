import cv2
img = cv2.imread("image.jpg")
cv2.imwrite("crop.jpg", img[100:400, 200:500])
