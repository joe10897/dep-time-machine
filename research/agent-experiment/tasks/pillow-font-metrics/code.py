from PIL import Image, ImageDraw, ImageFont

def badge_width(text):
    img = Image.new("RGB", (200, 50))
    draw = ImageDraw.Draw(img)
    return draw.textlength(text, font=ImageFont.load_default()) + 10
