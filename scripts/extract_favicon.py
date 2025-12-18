from PIL import Image
import os

def extract_icon(input_path, output_path):
    print(f"Processing {input_path}...")
    try:
        if not os.path.exists(input_path):
            print(f"Error: {input_path} not found.")
            return

        img = Image.open(input_path)
        img = img.convert("RGBA")
        
        # Get the bounding box of the non-transparent content
        bbox = img.getbbox()
        if not bbox:
            print("Image is empty (fully transparent).")
            return
            
        # Crop to content first to remove edge whitespace
        img_content = img.crop(bbox)
        width, height = img_content.size
        
        # Analyze columns to find the gap between Icon and Text
        # We assume Icon is on the left, Text on the right.
        # We look for a column that is fully transparent after seeing some content.
        
        split_x = width # Default to full width if no split found
        
        found_content = False
        gap_start = -1
        
        for x in range(width):
            is_column_empty = True
            for y in range(height):
                pixel = img_content.getpixel((x, y))
                if pixel[3] > 10: # If alpha > 10, it's not transparent
                    is_column_empty = False
                    break
            
            if not is_column_empty:
                found_content = True
                if gap_start != -1:
                    # We found content again after a gap? 
                    # If the gap was significant, maybe we already passed the icon.
                    # Let's verify gap size.
                    if (x - gap_start) > 5: # 5px gap minimum
                        split_x = gap_start
                        break
                    gap_start = -1 # Reset gap if it was just a tiny scratch
            else:
                if found_content and gap_start == -1:
                    gap_start = x
        
        # specific check if gap_start is still valid at the end
        if gap_start != -1 and split_x == width:
             split_x = gap_start

        print(f"Determined split point at x={split_x} (Total width={width})")
        
        icon_img = img_content.crop((0, 0, split_x, height))
        
        # Re-crop the icon to ensure it's tight
        icon_bbox = icon_img.getbbox()
        if icon_bbox:
            icon_img = icon_img.crop(icon_bbox)
        
        # Save as favicon.png
        icon_img.save(output_path, "PNG")
        print(f"Saved favicon icon to {output_path}")
        
    except Exception as e:
        print(f"Error processing image: {e}")

if __name__ == "__main__":
    extract_icon("public/logo.png", "public/favicon-icon.png")
