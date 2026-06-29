import cv2

image1= cv2.imread('lesson3/download (1).jpg',1)
image2= cv2.imread('lesson3/download (6).jpg',1)

cv2.imshow('image1',image1)
cv2.waitKey(0)
bordered_image=cv2.copyMakeBorder(image1,30,30,30,30,cv2.BORDER_CONSTANT,value=1)
cv2.imshow('bordered image',bordered_image)
cv2.waitKey(0)

bordered_image2=cv2.copyMakeBorder(image2,30,30,30,30,cv2.BORDER_CONSTANT,value=1)
cv2.imshow('bordered image2',bordered_image2)
cv2.waitKey(0)


cv2.destroyAllWindows()