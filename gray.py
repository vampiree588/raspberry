import cv2

# Load a color image
img = cv2.imread("C:\\Users\\Student\\# ney\\The_Classic_Ambassador_on_an_early_sunrise.jpg")

# Resize the image (e.g., width=800, height=600)
resized_img = cv2.resize(img, (800, 600))  

# Convert the image from BGR to Grayscale
gray = cv2.cvtColor(resized_img, cv2.COLOR_BGR2GRAY)

# Show the grayscale image
cv2.imshow("Gray", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()