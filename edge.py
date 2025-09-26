import cv2

# Load image in grayscale directly
img = cv2.imread("C:\\Users\\Student\\# ney\\The_Classic_Ambassador_on_an_early_sunrise.jpg",-1)

# Resize the image (e.g., width=800, height=600)
resized_img = cv2.resize(img, (800, 600))  

# Detect edges using Canny algorithm
edges = cv2.Canny(resized_img, 100, 200)

# Show detected edges
cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()