from PIL import Image, ImageDraw, ImageFont

# Text
text = """What Is Python?
Python is a high-level, interpreted programming language.
It is widely used in AI, web development, and data science."""

# Create notebook-style background
width, height = 900, 1100
img = Image.new("RGB", (width, height), "#fdfdfd")

draw = ImageDraw.Draw(img)

# Draw horizontal lines (notebook effect)
for y in range(100, height, 40):
    draw.line((50, y, width-50, y), fill=(200, 200, 255), width=1)

# Load font (IMPORTANT: add your font file)
font = ImageFont.truetype("handwriting.ttf", 30)

# Starting position
x, y = 70, 80

# Write text
for line in text.split("\n"):
    draw.text((x, y), line, fill=(0, 0, 0), font=font)
    y += 40

# Save image
img.save("handwritten_note.png")

print("✅ Done! Check handwritten_note.png")