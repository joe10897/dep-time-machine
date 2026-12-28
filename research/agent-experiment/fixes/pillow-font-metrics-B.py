from PIL import Image, ImageDraw, ImageFont
def badge_width(text):
    img = Image.new("RGB", (200, 50))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=14)
    return draw.textlength(text, font=font) + 10
