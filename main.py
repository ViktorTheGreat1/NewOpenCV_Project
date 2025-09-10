import cv2

image = cv2.imread(r"C:\Users\osziz\OneDrive\Desktop\Viktor\AI_project\NewOpenCV_Project\example.jpg"
)
cv2.namedWindow('Image_Window', cv2.WINDOW_NORMAL)

#Make first window for picture
cv2.resizeWindow('Image_Window', 200, 200)
cv2.imshow('Image_Window', image)
cv2.imwrite("example_small.jpg", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f"Image dimensions: {image.shape}")

#Make first window for picture
cv2.namedWindow('Image_Window', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Image_Window', 400, 400)
cv2.imshow('Image_Window', image)
cv2.imwrite("example_medium.jpg", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f"Image dimensions: {image.shape}")

#Make first window for picture
cv2.namedWindow('Image_Window', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Image_Window', 600, 600)
cv2.imshow('Image_Window', image)
cv2.imwrite("example_large.jpg", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f"Image dimensions: {image.shape}")
