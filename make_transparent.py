from PIL import Image
import os

input_path = r'C:\Users\Admin\Desktop\News technology online\logo.webp'
output_path = r'C:\Users\Admin\Desktop\News technology online\logo.webp' # Overwrite with transparent version

def make_transparent(in_path, out_path):
    img = Image.open(in_path).convert("RGBA")
    datas = img.getdata()

    new_data = []
    # Threshold for white background
    threshold = 240 
    for item in datas:
        # If r, g, b are all above threshold, make it transparent
        if item[0] > threshold and item[1] > threshold and item[2] > threshold:
            new_data.append((255, 255, 255, 0))
        else:
            new_data.append(item)

    img.putdata(new_data)
    img.save(out_path, "WEBP", quality=95, lossless=True)
    print(f"Made {out_path} transparent.")

if __name__ == "__main__":
    make_transparent(input_path, output_path)
