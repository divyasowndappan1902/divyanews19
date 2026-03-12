
from PIL import Image
import os

def process_hero_image(input_path, output_path):
    img = Image.open(input_path)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    quality = 85
    img.save(output_path, 'WEBP', quality=quality)
    
    size_kb = os.path.getsize(output_path) / 1024
    while size_kb > 98 and quality > 10:
        quality -= 5
        img.save(output_path, 'WEBP', quality=quality)
        size_kb = os.path.getsize(output_path) / 1024
        
    print(f"Saved {output_path} with size {size_kb:.2f} KB (Quality: {quality})")

input_img = r"C:\Users\Admin\.gemini\antigravity\brain\7cdfd899-5eb2-45cf-99a6-15c6424674bc\white_tech_hero_bg_1773307663879.png"
output_img = r"C:\Users\Admin\Desktop\News technology online\index2-hero.webp"

process_hero_image(input_img, output_img)
