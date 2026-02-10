from PIL import Image
import os

def create_small_pdf_from_image(image_path, output_pdf_path, target_size_kb=70):
    """
    Create a PDF from image with size optimization
    """
    # Open and optimize image
    img = Image.open(image_path)
    
    # Convert to RGB
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Set initial quality
    quality = 90
    
    # Try different quality settings
    for q in range(90, 40, -5):
        temp_pdf = "temp.pdf"
        img.save(temp_pdf, "PDF", quality=q, optimize=True)
        
        size_kb = os.path.getsize(temp_pdf) / 1024
        
        if size_kb <= target_size_kb:
            os.rename(temp_pdf, output_pdf_path)
            print(f"PDF created: {output_pdf_path}")
            print(f"Size: {size_kb:.2f} KB")
            return size_kb
        
        # If too large, resize image
        if q == 45:  # After trying quality, resize
            new_width = int(img.width * 0.7)
            new_height = int(img.height * 0.7)
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            quality = 85
    
    # Final save
    img.save(output_pdf_path, "PDF", quality=75, optimize=True)
    final_size = os.path.getsize(output_pdf_path) / 1024
    print(f"PDF created: {output_pdf_path}")
    print(f"Final size: {final_size:.2f} KB")
    
    return final_size

# Usage
create_small_pdf_from_image("your_image.jpeg", "output.pdf", target_size_kb=70)