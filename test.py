import cv2
import pytesseract
from PIL import Image
from time import sleep
d={'A':'hi','B':'hello','c':'how'}
text=''
cap = cv2.VideoCapture(0)
# pytesseract.pytesseract.tesseract_cmd ="C:\Users\abhin\AppData\Local\Programs\Python\Python311\Lib\site-packages\pytesseract-0.3.10.dist-info"

ret, frame = cap.read()

cap.release()

gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

image = Image.fromarray(gray_frame)

text = pytesseract.image_to_string(image)  

for i in d:
    if text==i:
        print(d[i])
        break
else:
    print("invaild")
   

print("Extracted Text:")
print(text)

cv2.imshow('Captured Image', frame)
cv2.waitKey(0)
cv2.destroyAllWindows()