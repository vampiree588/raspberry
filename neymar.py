import cv2
import cv2   # Import OpenCV library

# Read an image from file
img = cv2.imread("C:\\Users\\Student\\# ney\\The_Classic_Ambassador_on_an_early_sunrise.jpg")   # Replace with your image filename

# Resize the image (e.g., width=800, height=600)
resized_img = cv2.resize(img, (800, 600))  

# Show the resized image in a new window
cv2.imshow("Image", resized_img)

# Wait until a key is pressed (0 = wait forever)
cv2.waitKey(0)

# Close all OpenCV windows
cv2.destroyAllWindows()
