from PIL import Image

RAMP = " .'^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$`"


def rgb_to_ascii(r: int, g: int, b: int) -> str:
    brightness = 0.299 * r + 0.587 * g + 0.114 * b
    index = int((brightness / 255) * (len(RAMP) - 1))
    return RAMP[index]


def resize_for_ascii(img: Image.Image, new_width: int = 120, aspect_ratio: float = 0.55) -> Image.Image:
    width, height = img.size
    new_height = max(1, int(height * (new_width / width) * aspect_ratio))
    return img.resize((new_width, new_height), Image.Resampling.LANCZOS)


def main() -> None:
    with Image.open("image.jpg") as raw_img:
        img = resize_for_ascii(raw_img.convert("RGB"), new_width=120)

    pixels = img.load()
    width, height = img.size
    lines = [
        "".join(rgb_to_ascii(*pixels[x, y]) for x in range(width))
        for y in range(height)
    ]
    ascii_art = "\n".join(lines)

    with open("converted.txt", "w", encoding="utf-8") as f:
        f.write(ascii_art)

    print(ascii_art)


if __name__ == "__main__":
    main()
    file = open("ascii_viewer.py", "r")
    exec(file.read())
