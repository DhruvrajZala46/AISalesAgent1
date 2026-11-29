# Put a generated background image into the scene: plates/<name>.png at 3840x2160 (2x) and plates/<name>_blur.png
# (the same blur as make_plates.js: 22 css px = 44 px at 2x, scaled 1.04 about the centre). For "room" it also makes
# roomY, the yellow-tinted copy used for the infographic.
# usage: python3 -I use_plate.py <name> <source image>
import sys
from PIL import Image, ImageFilter, ImageOps
name, src = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
W, H = 3840, 2160
r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
x0, y0 = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((x0, y0, x0 + W, y0 + H))
def save(img, n):
    img.save(f'plates/{n}.png')
    b = img.filter(ImageFilter.GaussianBlur(44)); s = 1.04
    b = b.resize((round(W * s), round(H * s)), Image.LANCZOS); dx, dy = (b.width - W) // 2, (b.height - H) // 2
    b.crop((dx, dy, dx + W, dy + H)).save(f'plates/{n}_blur.png'); print('saved', n)
save(im, name)
if name == 'room':
    g = ImageOps.grayscale(im); y = ImageOps.colorize(g, black='#b8860b', mid='#f2c230', white='#fff3b0')
    save(Image.blend(y, im, .12), 'roomY')
