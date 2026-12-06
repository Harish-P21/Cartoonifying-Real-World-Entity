
import cv2
import os

def cartoonify_image(image_path):

    # Read image
    img = cv2.imread(image_path)

    if img is None:
        print("Error: Image not found!")
        return

    print("Image loaded successfully!")

    # Original dimensions
    height, width = img.shape[:2]

    # Resize image to fit screen
    screen_width = 400
    screen_height = 600

    scale = min(
        screen_width / width,
        screen_height / height,
        1
    )

    new_width = int(width * scale)
    new_height = int(height * scale)

    img = cv2.resize(
        img,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA
    )

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Smooth grayscale
    gray_blur = cv2.medianBlur(gray, 7)

    # Edge detection
    edges = cv2.adaptiveThreshold(
        gray_blur,
        255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9,
        5
    )

    # Smooth colours
    color = cv2.bilateralFilter(
        img,
        9,
        100,
        100
    )

    # Cartoon effect
    cartoon = cv2.bitwise_and(
        color,
        color,
        mask=edges
    )

    # Save output
    output_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "cartoon_output.jpg"
    )

    cv2.imwrite(
        output_path,
        cartoon,
        [cv2.IMWRITE_JPEG_QUALITY, 100]
    )

    print("Cartoon image saved successfully!")
    print("Output:", output_path)

    # Display windows
    cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
    cv2.namedWindow("Cartoon Image", cv2.WINDOW_NORMAL)

    cv2.resizeWindow("Original Image", 400, 600)
    cv2.resizeWindow("Cartoon Image", 400, 600)

    cv2.imshow("Original Image", img)
    cv2.imshow("Cartoon Image", cartoon)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Main program
image_path = input("Enter image path: ").strip().strip('"')

cartoonify_image(image_path)
