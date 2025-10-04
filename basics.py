import cv2
import os

image=cv2.imread('images/pikachu.png',1)
unicorn=cv2.imread('images/unicorn.jpg',0)
'''os.chdir('C:/Users/ffion/OneDrive/python open cv/images')'''
cv2.imwrite('unicorngrey.png',unicorn)
cv2.imshow('window',image)


cv2.imshow('w',unicorn)
cv2.waitKey(0)

cv2.destroyAllWindows()

i=cv2.imread('images/unicorn.jpg',0)
print(i.shape)
cv2.imshow('unicorn',i)
'''b,g,r=cv2.split(i)'''
'''cv2.imshow('lue',b)
cv2.imshow('green',g)
cv2.imshow('red',r)
cv2.waitKey(0)'''

image2=cv2.imread('images/pikachu.png',cv2.IMREAD_GRAYSCALE)
print(image2.shape)
colorimage=cv2.cvtColor(image2,cv2.COLOR_GRAY2BGR)
cv2.imshow('color',colorimage)
cv2.imshow('gray',image2)
cv2.waitKey(0)

unicorng=cv2.imread('images/unicorngrey.png')
print(unicorng.shape)