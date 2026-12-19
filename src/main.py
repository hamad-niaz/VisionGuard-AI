
import cv2
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_PATH = BASE_DIR / "data" / "test.jpg.png"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

def main():

    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Read image
    image = cv2.imread(str(IMAGE_PATH))

    if image is None:
        print("Error: Image not found!")
        return

    print("Image loaded successfully!")
    print("Original Shape:", image.shape)

    # 1. Resize image
    resized = cv2.resize(image, (640, 480))

    # 2. Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 3. Apply Gaussian Blur
    blurred = cv2.GaussianBlur(image, (5, 5), 0)

    # 4. Edge Detection
    edges = cv2.Canny(gray, 100, 200)

    # Save processed images
    cv2.imwrite(str(OUTPUT_DIR / "resized.jpg"), resized)
    cv2.imwrite(str(OUTPUT_DIR / "grayscale.jpg"), gray)
    cv2.imwrite(str(OUTPUT_DIR / "blurred.jpg"), blurred)
    cv2.imwrite(str(OUTPUT_DIR / "edges.jpg"), edges)

    print("\nImage Processing Completed!")
    print("Processed images saved in:", OUTPUT_DIR)

    # Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Resized Image", resized)
    cv2.imshow("Grayscale Image", gray)
    cv2.imshow("Blurred Image", blurred)
    cv2.imshow("Edge Detection", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
