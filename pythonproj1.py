#python sem2 project
import pytesseract
import PIL.Image
import cv2

myconfig =r"--psm 6 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
path="C:\\Users\\abhin\\~Python\\archive\\images\\Cars11.png"

#now using opencv
img = cv2.imread(path)
height,width, _ = img.shape

img=cv2.cvtColor( img, cv2.COLOR_BGR2GRAY) 
img=cv2.GaussianBlur( img, (5, 5), 0) 


boxes=pytesseract.image_to_boxes(img,config=myconfig)
for box in boxes.splitlines():
    box=box.split(" ")
    pt1=(int(box[1]),height-int(box[2]))
    pt2=(int(box[3]),height-int(box[4]))
    color=(0,255,0)
    img=cv2.rectangle(img, pt1,pt2,color)
cv2.imshow("img",img)
cv2.waitKey(0)
for i in range(3,14):
    print(i)
    text=pytesseract.image_to_string(PIL.Image.open(path),config=r"--psm {} --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789".format(i))
    print(text)