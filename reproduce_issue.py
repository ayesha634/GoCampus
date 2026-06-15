from PIL import Image
import os

def validate_photo_logic(image_path):
    try:
        img = Image.open(image_path)
        img.verify()
        img = Image.open(image_path) # Re-open after verify
        
        width, height = img.size
        print(f"Dimensions: {width}x{height}")
        
        gray = img.convert('L')
        hist = gray.histogram()
        total_pixels = width * height
        dark_pixels = sum(hist[:30])
        bright_pixels = sum(hist[225:])
        
        ratio = (dark_pixels + bright_pixels) / total_pixels
        print(f"Dark pixels: {dark_pixels}")
        print(f"Bright pixels: {bright_pixels}")
        print(f"Total pixels: {total_pixels}")
        print(f"Contrast Ratio: {ratio:.4f}")
        
        if ratio > 0.60:
            print("FAIL: Image looks like a QR code or document.")
            return False
        else:
            print("PASS: Image is accepted.")
            return True
            
    except Exception as e:
        print(f"Error: {e}")
        return False

# Test with the uploaded image
image_path = r"C:/Users/akank/.gemini/antigravity/brain/c9935032-b183-44a7-9149-dc7724fe2947/uploaded_image_1_1764260346447.jpg"
if os.path.exists(image_path):
    print(f"Testing image: {image_path}")
    validate_photo_logic(image_path)
else:
    print(f"Image not found at {image_path}")
