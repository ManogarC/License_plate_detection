# License Plate Detection using AI

## Overview
This project focuses on detecting vehicle license plates and extracting their alphanumeric content using computer vision and optical character recognition (OCR) techniques. It processes both static images and live video streams to identify and read license plates accurately.

---

## Features

### License Plate Detection
- Implemented using OpenCV  
- Supports both images and real-time video streams  

### Image Preprocessing Techniques
- Grayscale conversion  
- Bilateral filtering (noise reduction while preserving edges)  
- Edge detection (Canny)  
- Contour-based region extraction  

### OCR Integration
- Tesseract OCR  
- EasyOCR  
- Extracts alphanumeric characters from detected plates  

### Enhanced Accuracy
- Improved preprocessing pipeline  
- Better character recognition through optimized image cleaning  

### Image Processing Utilities
- Rotation correction for skewed plates  
- Visualization of detected regions  

---

## Tech Stack

- Programming Language: Python  

- Libraries Used:
  - OpenCV  
  - NumPy  
  - Matplotlib  
  - Imutils  
  - Tesseract OCR  
  - EasyOCR  

---

## Workflow

1. Input Acquisition  
   - Capture image or video frame  

2. Preprocessing  
   - Convert to grayscale  
   - Apply bilateral filtering  
   - Perform edge detection  

3. Plate Detection  
   - Find contours  
   - Identify candidate regions  
   - Extract license plate area  

4. Post-processing  
   - Correct orientation (rotation)  
   - Enhance image clarity  

5. Text Extraction  
   - Apply OCR (Tesseract / EasyOCR)  
   - Extract and display license number  

---

## Output

- Detected license plate highlighted in the image/video  
- Extracted text displayed on screen or saved for further use  

---

## Applications

- Traffic monitoring systems  
- Automated toll collection  
- Parking management systems  
- Law enforcement and surveillance  

---

## Future Improvements

- Improve detection accuracy under low lighting  
- Support multiple plates in a single frame  
- Integrate with database for vehicle tracking  
- Deploy as a real-time web or mobile application  
