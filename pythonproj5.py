import cv2
import imutils
import easyocr
import numpy as np

#img = cv2.imread("C:\\Users\\abhin\\~Python\\archive\\images\\Cars11.png")
path=cv2.VideoCapture(0)
#"C:\\Users\\abhin\\~Python\\archive\\images\\Cars14.png"
ret,img = path.read()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

bfilter = cv2.bilateralFilter(gray, 11, 17, 17)

edged = cv2.Canny(bfilter, 30, 200)

contours = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
contours = imutils.grab_contours(contours)
contours = sorted(contours, key=cv2.contourArea, reverse=True)[:10]

plate_contour = None
for contour in contours:
    epsilon = 0.02 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    if len(approx) == 4:
        plate_contour = approx
        break

if plate_contour is not None:
    mask = np.zeros(gray.shape, np.uint8)
    cv2.drawContours(mask, [plate_contour], 0, 255, -1)
    masked_image = cv2.bitwise_and(img, img, mask=mask)

    # Crop the license plate region
    (x, y, w, h) = cv2.boundingRect(plate_contour)
    plate = masked_image[y:y + h, x:x + w]

    # Convert cropped image to grayscale
    plate_gray = cv2.cvtColor(plate, cv2.COLOR_BGR2GRAY)

    # Use EasyOCR for text extraction
    reader = easyocr.Reader(['en'])
    result = reader.readtext(plate_gray)

    # Print the result
    print(result)

    # Display the cropped plate
    cv2.imshow('License Plate', plate)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("License plate not found.")
