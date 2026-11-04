from PIL import Image, ImageDraw

def generate_dino_logo():
    # Create a 512x512 logo image with a sleek dark slate background
    img = Image.new("RGBA", (512, 512), (15, 23, 42, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw a stylized dinosaur silhouette (body, neck, head, tail, legs, eye)
    # Body
    draw.ellipse([150, 250, 380, 420], fill=(34, 197, 94, 255)) # Emerald Green
    # Head & Neck
    draw.polygon([(280, 280), (380, 200), (430, 250), (320, 330)], fill=(34, 197, 94, 255))
    # Tail
    draw.polygon([(160, 300), (60, 240), (120, 350)], fill=(34, 197, 94, 255))
    # Legs
    draw.rectangle([180, 400, 230, 480], fill=(34, 197, 94, 255))
    draw.rectangle([290, 400, 340, 480], fill=(34, 197, 94, 255))
    # Eye
    draw.ellipse([385, 215, 405, 235], fill=(255, 255, 255, 255))
    draw.ellipse([393, 220, 401, 230], fill=(15, 23, 42, 255))
    
    # Save as PNG
    img.save("dino_logo.png")
    print("Dino logo generated successfully as dino_logo.png")

if __name__ == "__main__":
    generate_dino_logo()
