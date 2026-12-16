"""Draws the loot (bag) icons in icons/loot/ in the style of the others: a padded sack with a thick dark
outline, glossy shading and the set's gold "!" on its front. Drawn at 1024 px, saved at 128 px like the
rest (32-bit uncompressed TGA, top-left origin). Also writes media/loot_icons.png, a preview sheet.

    python tools/make_bags.py
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 1024                      # drawing size
OUT = 128                     # saved size (the other icons' size)
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTLINE = np.array([28, 16, 10], np.float32)


def blank():
    return Image.new("L", (N, N), 0)


def arr(img):
    return np.asarray(img, np.float32) / 255.0


def smooth(mask, radius):
    """rounds a shape's corners: blur, then cut at half"""
    b = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    a = arr(b)
    return np.clip((a - 0.5) * 6 + 0.5, 0, 1)


def grow(mask, radius):
    """the shape grown by about radius px (the outline)"""
    b = arr(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius)))
    return np.clip(b * 6, 0, 1)


def bevel(mask, radius):
    """1 deep inside the shape, falling towards its edges"""
    b = arr(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius)))
    return np.clip((b - 0.5) * 2, 0, 1)


Y, X = np.mgrid[0:N, 0:N].astype(np.float32) / N


def shade(mask, base, light=(0.25, 0.2), spread=0.55, bev=40, gloss=0.35):
    """colour for a shape: lit from the top left, darker at its edges, a soft gloss spot"""
    base = np.array(base, np.float32)
    d = np.hypot(X - light[0], Y - light[1])
    lit = np.clip(1.4 - d / spread * 0.9, 0.4, 1.4)
    b = bevel(mask, bev)
    k = lit * (0.55 + 0.45 * b)
    col = base[None, None, :] * k[..., None]
    spot = np.exp(-(((X - light[0] - 0.08) / 0.09) ** 2 + ((Y - light[1] - 0.12) / 0.06) ** 2))
    col = col + 255 * gloss * spot[..., None] * mask[..., None]
    return np.clip(col, 0, 255)


def layer(canvas, mask, color):
    """paints color (H x W x 3, or one RGB) through mask over canvas (H x W x 4, float 0..255)"""
    if np.ndim(color) == 1:
        color = np.broadcast_to(np.array(color, np.float32), canvas[..., :3].shape)
    a = mask[..., None]
    canvas[..., :3] = canvas[..., :3] * (1 - a) + color * a
    canvas[..., 3] = canvas[..., 3] * (1 - mask) + 255 * mask


def poly(points, radius=0):
    img = blank()
    ImageDraw.Draw(img).polygon([(x * N, y * N) for x, y in points], fill=255)
    m = arr(img)
    return smooth(m, radius) if radius else m


def ellipse(cx, cy, rx, ry):
    img = blank()
    ImageDraw.Draw(img).ellipse([(cx - rx) * N, (cy - ry) * N, (cx + rx) * N, (cy + ry) * N], fill=255)
    return arr(img)


def sack_shapes(cx=0.5, top=0.17, scale=1.0):
    """masks of the sack's parts: body, ruffle (the cloth above the tie), rope"""
    def P(x, y):
        return (cx + (x - 0.5) * scale, top + (y - 0.17) * scale)
    # body: a rounded pouch, narrow at the neck
    body = ellipse(*P(0.5, 0.66), 0.33 * scale, 0.255 * scale)
    body = np.maximum(body, poly([P(0.385, 0.37), P(0.615, 0.37), P(0.80, 0.58), P(0.20, 0.58)]))
    body = smooth(body, 14 * scale)
    # ruffle: the cloth flaring out above the tie, with a wavy top edge
    pts = [P(0.40, 0.385)]
    n = 7
    for i in range(n + 1):
        t = i / n
        x = 0.27 + 0.46 * t
        y = 0.215 - 0.045 * np.sin(np.pi * t) + (0.03 if i % 2 else -0.012)
        pts.append(P(x, y))
    pts.append(P(0.60, 0.385))
    ruffle = smooth(poly(pts), 10 * scale)
    # rope: a band round the neck, a knot and two loose ends
    rope = poly([P(0.355, 0.345), P(0.645, 0.345), P(0.655, 0.405), P(0.345, 0.405)], 8 * scale)
    knot = ellipse(*P(0.60, 0.375), 0.045 * scale, 0.04 * scale)
    end1 = poly([P(0.585, 0.39), P(0.625, 0.39), P(0.60, 0.51), P(0.565, 0.505)], 5 * scale)
    end2 = poly([P(0.615, 0.39), P(0.655, 0.39), P(0.685, 0.49), P(0.65, 0.50)], 5 * scale)
    rope = np.maximum.reduce([rope, knot, end1, end2])
    return body, ruffle, rope


def bang(cx, top, h, colors=((255, 232, 96), (214, 140, 18))):
    """the set's "!": a bar narrowing downwards and a square dot, as masks + its colour"""
    w_top, w_bot = 0.33 * h, 0.245 * h
    bar = poly([(cx - w_top / 2, top), (cx + w_top / 2, top), (cx + w_bot / 2, top + 0.66 * h),
                (cx - w_bot / 2, top + 0.66 * h)], 6)
    s = 0.265 * h
    dot = poly([(cx - s / 2, top + 0.76 * h), (cx + s / 2, top + 0.76 * h), (cx + s / 2, top + 0.76 * h + s),
                (cx - s / 2, top + 0.76 * h + s)], 6)
    m = np.maximum(bar, dot)
    c0, c1 = np.array(colors[0], np.float32), np.array(colors[1], np.float32)
    t = np.clip((Y - top) / h, 0, 1)[..., None]
    col = c0 * (1 - t) + c1 * t
    # bevel: a light stripe down its left half
    stripe = np.clip(1 - np.abs(X - (cx - 0.045 * h)) / (0.05 * h), 0, 1)
    col = col + 80 * stripe[..., None]
    col = col * (1 - 0.25 * np.clip((X - cx) / (0.13 * h), 0, 1))[..., None]
    return m, np.clip(col, 0, 255)


def sack(base, rope_color=(222, 170, 70), mark=True, mark_colors=None, cx=0.5, top=0.17, scale=1.0, folds=True):
    """the whole sack on a transparent canvas"""
    canvas = np.zeros((N, N, 4), np.float32)
    body, ruffle, rope = sack_shapes(cx, top, scale)
    allm = np.maximum.reduce([body, ruffle, rope])
    layer(canvas, grow(allm, 16 * scale), OUTLINE)
    # ruffle behind, a bit darker; its inside (the opening) darker still
    layer(canvas, ruffle, shade(ruffle, np.array(base) * 0.82, bev=18 * scale, gloss=0.15))
    layer(canvas, grow(body, 9 * scale) * body.clip(0, 1) * 0 + grow(body, 9 * scale), OUTLINE)
    layer(canvas, body, shade(body, base, bev=46 * scale, gloss=0.32))
    if folds:  # two soft fold creases from the neck down
        for dx in (-0.09, 0.1):
            f = poly([((cx + (dx * 0.4) * scale) - 0.006, top + 0.24 * scale), ((cx + dx * 0.4 * scale) + 0.006, top + 0.24 * scale),
                      (cx + dx * scale * 1.9 + 0.01, top + 0.52 * scale), (cx + dx * scale * 1.9 - 0.012, top + 0.52 * scale)], 9)
            layer(canvas, smooth(f, 6) * body * 0.18, OUTLINE)
    layer(canvas, grow(rope, 7 * scale), OUTLINE)
    layer(canvas, rope, shade(rope, rope_color, bev=10 * scale, gloss=0.25))
    if mark:
        m, col = bang(cx, top + 0.34 * scale, 0.385 * scale, mark_colors or ((255, 232, 96), (214, 140, 18)))
        layer(canvas, grow(m, 12 * scale), OUTLINE)
        layer(canvas, m, col)
    return canvas


def circle_badge(inner):
    """the circle set's round frame (dark disc, gold ring) around a smaller drawing"""
    canvas = np.zeros((N, N, 4), np.float32)
    outer = ellipse(0.5, 0.5, 0.44, 0.44)
    layer(canvas, grow(outer, 14), OUTLINE)
    layer(canvas, outer, shade(outer, (232, 176, 40), bev=20, gloss=0.3))
    disc = ellipse(0.5, 0.5, 0.375, 0.375)
    layer(canvas, grow(disc, 6), OUTLINE)
    layer(canvas, disc, shade(disc, (70, 46, 26), bev=60, gloss=0.08))
    a = inner[..., 3:4] / 255
    canvas[..., :3] = canvas[..., :3] * (1 - a) + inner[..., :3] * a
    canvas[..., 3] = np.maximum(canvas[..., 3], inner[..., 3])
    return canvas


def save(canvas, name):
    img = Image.fromarray(canvas.clip(0, 255).astype(np.uint8), "RGBA").resize((OUT, OUT), Image.LANCZOS)
    path = os.path.join(HERE, "icons", "loot", "bag_" + name + ".tga")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    px = np.asarray(img)
    header = bytes([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, OUT & 255, OUT >> 8, OUT & 255, OUT >> 8, 32, 0x28])
    with open(path, "wb") as f:   # BGRA, top-left origin (like the others)
        f.write(header + px[..., [2, 1, 0, 3]].tobytes())
    return img


LEATHER = (150, 96, 52)
ICONS = [
    ("leather", lambda: sack(LEATHER)),
    ("red", lambda: sack((196, 40, 34))),
    ("blue", lambda: sack((40, 92, 200))),
    ("green", lambda: sack((52, 150, 52))),
    ("purple", lambda: sack((140, 52, 186))),
    ("gold", lambda: sack((235, 176, 36), rope_color=(150, 96, 52), mark_colors=((255, 90, 70), (160, 16, 10)))),
    ("plain", lambda: sack(LEATHER, mark=False)),
    ("circle", lambda: circle_badge(sack((196, 136, 74), mark=False, top=0.255, scale=0.66))),
]

if __name__ == "__main__":
    sheet = Image.new("RGBA", (256 * len(ICONS), 256), (40, 40, 40, 255))
    for i, (name, make) in enumerate(ICONS):
        img = save(make(), name)
        sheet.alpha_composite(img.resize((256, 256), Image.LANCZOS), (i * 256, 0))
        print("icons/loot/bag_%s.tga" % name)
    sheet.save(os.path.join(HERE, "media", "loot_icons.png"))
