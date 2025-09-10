import cv2
import numpy as np

img = cv2.imread(r"C:\Users\TANVI\Downloads\Opencv\img-2 (1).jpg")
if img is None:
    raise ValueError("Image not found!")

h, w = img.shape[:2]

lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
l, a, b = cv2.split(lab)

clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
cl = clahe.apply(l)
enhanced = cv2.cvtColor(cv2.merge((cl, a, b)), cv2.COLOR_LAB2BGR)

gray = cv2.cvtColor(enhanced, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5,5), 0)
_, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)

contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
mask = np.zeros((h,w), np.uint8)
if contours:
    c = max(contours, key=cv2.contourArea)
    cv2.drawContours(mask, [c], -1, 255, -1)

mask_3 = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

subject = cv2.bitwise_and(enhanced, enhanced, mask=mask)
background = cv2.bitwise_and(enhanced, enhanced, mask=cv2.bitwise_not(mask))
background_gray = cv2.cvtColor(background, cv2.COLOR_BGR2GRAY)
background_gray = cv2.cvtColor(background_gray, cv2.COLOR_GRAY2BGR)

edges = cv2.Canny(enhanced, 100, 200)
edges_col = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

variant1 = enhanced.copy()
variant2 = cv2.add(subject, background_gray) 
variant3 = cv2.addWeighted(enhanced, 1, edges_col, 0.5, 0) 
subject_smooth = cv2.bilateralFilter(subject, 15, 75, 75)
background_blur = cv2.GaussianBlur(background_gray, (15,15), 0)
combined = cv2.add(subject_smooth, background_blur)
variant4 = cv2.addWeighted(combined, 1, edges_col, 0.3, 0) 


variant5 = cv2.addWeighted(enhanced, 1.2, np.zeros_like(enhanced), 0, 30) 
variant6 = cv2.applyColorMap(enhanced, cv2.COLORMAP_COOL) 
variant7 = cv2.convertScaleAbs(enhanced, alpha=1.5, beta=0)  
variant8 = cv2.bitwise_not(enhanced) 

def resize(img, scale=0.35):
    return cv2.resize(img, (int(w*scale), int(h*scale)))

variants = [variant1, variant2, variant3, variant4,
            variant5, variant6, variant7, variant8]

resized = [resize(v) for v in variants]

row1 = np.hstack(resized[:4])
row2 = np.hstack(resized[4:])
montage = np.vstack((row1, row2))

cv2.imwrite(r"C:\\Users\\TANVI\\Downloads\\Opencv\\stylized_result.jpg", montage)
cv2.imshow("Multiple Color Pops", montage)

cv2.waitKey(0)
cv2.destroyAllWindows()
