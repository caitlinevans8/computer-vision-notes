import cv2
img = cv2.imread("image.jpg")
(h, w) = img.shape[:2]
M = cv2.getRotationMatrix2D((w//2, h//2), 45, 1.0)
rotated = cv2.warpAffine(img, M, (w, h))
cv2.imwrite("rotated.jpg", rotated)
