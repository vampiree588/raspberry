import cv2

# Load image
img = cv2.imread("C:\\Users\\Student\\# ney\\The_Classic_Ambassador_on_an_early_sunrise.jpg")

# Resize the image (e.g., width=800, height=600)
resized_img = cv2.resize(img, (800, 600))  

# Write text on the image
cv2.putText(resized_img, "AMBASSADOR!!", (200, 580),    # Position (x,y)
            cv2.FONT_HERSHEY_SIMPLEX,           # Font type
            2,                                  # Font scale (size)
            (0, 0, 0),                    # Color (white)
            5)                                  # Thickness

# Show image with text
cv2.imshow("Text", resized_img)
cv2.waitKey(0)
cv2.destroyAllWindows()