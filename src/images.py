"""One-time image pipeline. Put the original job photos in a folder and run:

    python3 src/images.py /path/to/originals

Originals are named diedrich-epoxy-flooring-galleryN.jpg (as on the old site).
Writes responsive WebP files into site/img/.
"""
import os
import sys
from PIL import Image, ImageOps, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
from photos import PHOTOS, HEROES, PORTRAIT_WIDTHS, HERO_PORTRAIT_WIDTHS, HERO_LANDSCAPE_WIDTHS

OUT = os.path.join(os.path.dirname(__file__), "..", "site", "img")


def load(src_dir, num):
    im = Image.open(os.path.join(src_dir, f"diedrich-epoxy-flooring-gallery{num}.jpg"))
    return ImageOps.exif_transpose(im).convert("RGB")


def save(im, name, q=50, blur=0.7):
    # Phone photos carry sensor noise that WebP spends most of its bytes on.
    # A sub-pixel blur after downscaling removes the noise, not the flake detail.
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    im.save(os.path.join(OUT, name), "WEBP", quality=q, method=6)


def crop_ratio(im, ratio, focus=0.5):
    """Crop to width/height ratio, keeping a vertical focus point."""
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio)
        x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio)
    y = int((h - nh) * focus)
    return im.crop((0, y, w, y + nh))


def main(src_dir):
    os.makedirs(OUT, exist_ok=True)
    for key, (num, slug, _alt, _kind) in PHOTOS.items():
        im = load(src_dir, num)
        im = crop_ratio(im, 3 / 4) if im.width < im.height else crop_ratio(im, 4 / 3)
        for w in PORTRAIT_WIDTHS:
            if w > im.width:
                continue
            h = round(im.height * w / im.width)
            save(im.resize((w, h), Image.LANCZOS), f"{slug}-{w}.webp")
    for name, (key, focus) in HEROES.items():
        num, slug = PHOTOS[key][0], PHOTOS[key][1]
        im = load(src_dir, num)
        p = crop_ratio(im, 3 / 4, focus)
        for w in HERO_PORTRAIT_WIDTHS:
            save(p.resize((w, round(w * 4 / 3)), Image.LANCZOS), f"hero-{name}-p{w}.webp", 45, 0.8)
        l = crop_ratio(im, 16 / 9, focus)
        for w in HERO_LANDSCAPE_WIDTHS:
            if w > l.width:
                w = l.width
            save(l.resize((w, round(w * 9 / 16)), Image.LANCZOS), f"hero-{name}-l{w}.webp", 45, 0.8)
    # Social share image (JPEG for widest support)
    num = PHOTOS[HEROES["home"][0]][0]
    og = crop_ratio(load(src_dir, num), 1200 / 630, 0.55).resize((1200, 630), Image.LANCZOS)
    og.save(os.path.join(OUT, "og-diedrich-epoxy-flooring.jpg"), "JPEG", quality=78, optimize=True, progressive=True)


if __name__ == "__main__":
    main(sys.argv[1])
