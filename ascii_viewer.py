from PIL import Image, ImageDraw, ImageFont

RAMP = " .>?i@"



def load_mono_font(size: int) -> ImageFont.ImageFont:
    candidates = [
        "DejaVuSansMono.ttf",
        "LiberationMono-Regular.ttf",
        "Consolas",
        "Courier New",
    ]
    for name in candidates:
        try:
            return ImageFont.truetype(name, size=size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def rgb_to_ascii(r: int, g: int, b: int) -> str:
    brightness = 0.299 * r + 0.587 * g + 0.114 * b
    index = int((brightness / 255) * (len(RAMP) - 1))
    return RAMP[index]


def resize_for_ascii(img: Image.Image, new_width: int = 120, aspect_ratio: float = 0.5) -> Image.Image:
    width, height = img.size
    new_height = max(1, int(height * (new_width / width) * aspect_ratio))
    return img.resize((new_width, new_height), Image.Resampling.LANCZOS)


def render_ascii_png(lines: list[str], output_path: str = "converted.png", font_size: int = 12) -> None:
    font = load_mono_font(font_size)

    bbox = font.getbbox("+")
    cell_w = max(1, bbox[2] - bbox[0])
    ascent, descent = font.getmetrics()
    cell_h = max(1, ascent + descent)

    rows = len(lines)
    cols = max((len(line) for line in lines), default=0)
    pad = 16

    canvas = Image.new(
        "RGB",
        (cols * cell_w + pad * 2, rows * cell_h + pad * 2),
        color="black",
    )
    draw = ImageDraw.Draw(canvas)

    for r_idx, line in enumerate(lines):
        y = pad + r_idx * cell_h
        for c_idx, ch in enumerate(line):
            if ch != " ":
                x = pad + c_idx * cell_w
                draw.text((x, y), ch, fill="white", font=font)

    canvas.save(output_path)


def main() -> None:
    with Image.open("image.jpg") as raw_img:
        img = resize_for_ascii(raw_img.convert("RGB"), new_width=120, aspect_ratio=0.5)

    pixels = img.load()
    width, height = img.size
    lines = [
        "".join(rgb_to_ascii(*pixels[x, y]) for x in range(width))
        for y in range(height)
    ]

    render_ascii_png(lines, "converted.png")


if __name__ == "__main__":
    main()
0