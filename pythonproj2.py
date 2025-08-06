import os
import cv2
import imutils
import matplotlib.pyplot as plt
import pytesseract
import PIL.Image
import math
import numpy as np

def dist(x1, x2, y1, y2):
    return ((x1-x2)**2+(y1-y2)**2)**0.5


path=cv2.VideoCapture(0)
#"C:\\Users\\abhin\\~Python\\archive\\images\\Cars14.png"
ret,image = path.read()

image = imutils.resize(image, width=500)
img=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

fig, ax = plt.subplots(2, 2, figsize=(10,7))
ax[0,0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
ax[0,0].set_title('Original Image')

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
ax[0,1].imshow(gray, cmap='gray')
ax[0,1].set_title('Grayscale Conversion')

gray = cv2.bilateralFilter(gray, 11, 17, 17)
ax[1,0].imshow(gray, cmap='gray')
ax[1,0].set_title('Bilateral Filter')

edged = cv2.Canny(gray, 170, 200)
ax[1,1].imshow(edged, cmap='gray')
ax[1,1].set_title('Canny Edges')

fig.tight_layout()
plt.show()

# # Find contours based on Edges
# cnts = cv2.findContours(edged.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)[0]
# cnts=sorted(cnts, key = cv2.contourArea, reverse = True)[:30] #sort contours based on their area keeping minimum required area as '30' (anything smaller than this will not be considered)
# NumberPlateCnt = None #we currently have no Number plate contour

# # loop over our contours to find the best possible approximate contour of number plate
# count = 0
# for c in cnts:
#         peri = cv2.arcLength(c, True)
#         approx = cv2.approxPolyDP(c, 0.02 * peri, True)
#         if len(approx) == 4:  # Select the contour with 4 corners
#             NumberPlateCnt = approx #This is our approx Number Plate Contour
#             x,y,w,h = cv2.boundingRect(c)
#             ROI = img[y:y+h, x:x+w]
#             break

# if NumberPlateCnt is not None:
#     # Drawing the selected contour on the original image
#     cv2.drawContours(image, [NumberPlateCnt], -1, (0,255,0), 3)

# plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
# plt.title("Detected license plate")
# plt.show()
# idx=0

# m=0
# # To find the index of coordinate with maximum y-coordinate
# for i in range(4):
#     if NumberPlateCnt[i][0][1]>m:
#         idx=i
#         m=NumberPlateCnt[i][0][1]

# # Assign index to the previous coordinate
# if idx==0:
#     pin=3
# else:
#     pin=idx-1

# # Assign index to the next coordinate
# if idx==3:
#     nin=0
# else:
#     nin=idx+1

# # Find distances between the acquired coordinate and its previous and next coordinate
# p=dist(NumberPlateCnt[idx][0][0], NumberPlateCnt[pin][0][0], NumberPlateCnt[idx][0][1], NumberPlateCnt[pin][0][1])
# n=dist(NumberPlateCnt[idx][0][0], NumberPlateCnt[nin][0][0], NumberPlateCnt[idx][0][1], NumberPlateCnt[nin][0][1])

# # The coordinate that has more distance from the acquired coordinate is the required second bottom-most coordinate
# if p>n:
#     if NumberPlateCnt[pin][0][0]<NumberPlateCnt[idx][0][0]:
#         left=pin
#         right=idx
#     else:
#         left=idx
#         right=pin
#     d=p
# else:
#     if NumberPlateCnt[nin][0][0]<NumberPlateCnt[idx][0][0]:
#         left=nin
#         right=idx
#     else:
#         left=idx
#         right=nin
#     d=n
# print(left, right)

# left_x=NumberPlateCnt[left][0][0]
# left_y=NumberPlateCnt[left][0][1]
# right_x=NumberPlateCnt[right][0][0]
# right_y=NumberPlateCnt[right][0][1]

# # Finding the angle of rotation by calculating sin of theta
# opp=right_y-left_y
# hyp=((left_x-right_x)**2+(left_y-right_y)**2)**0.5
# sin=opp/hyp
# theta=math.asin(sin)*57.2958

# # Rotate the image according to the angle of rotation obtained
# image_center = tuple(np.array(ROI.shape[1::-1]) / 2)
# rot_mat = cv2.getRotationMatrix2D(image_center, theta, 1.0)
# result = cv2.warpAffine(ROI, rot_mat, ROI.shape[1::-1], flags=cv2.INTER_LINEAR)

# # The image can be cropped after rotation( since rotated image takes much more height)
# if opp>0:
#     h=result.shape[0]-opp//2
# else:
#     h=result.shape[0]+opp//2

# result=result[0:h, :]
# plt.imshow(result)
# plt.title("Plate obtained after rotation")
# plt.show()


#     # Find bounding box and extract ROI
# plt.imshow(ROI)
# plt.title("Extracted license plate")
# plt.show()

text=pytesseract.image_to_string(edged,config=r"--psm 6 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
print(text)