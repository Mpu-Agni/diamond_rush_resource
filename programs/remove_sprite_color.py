"""Make exact #ff00ff pixels transparent in a folder of PNG sprites."""

import argparse
from pathlib import Path

from PIL import Image


def remove_sprite_color(input_folder: Path, output_folder: Path) -> int:
    input_folder = input_folder.resolve()
    output_folder = output_folder.resolve()
    if not input_folder.is_dir():
        raise ValueError(f"Input folder does not exist: {input_folder}")
    if input_folder == output_folder or input_folder in output_folder.parents:
        raise ValueError("Output folder must be outside the input folder.")

    count = 0
    for source in sorted(input_folder.rglob("*")):
        if not source.is_file() or source.suffix.lower() != ".png":
            continue
        destination = output_folder / source.relative_to(input_folder)
        with Image.open(source) as image:
            rgba = image.convert("RGBA")
            rgba.putdata([
                (r, g, b, 0) if (r, g, b) == (255, 0, 255) else (r, g, b, a)
                for r, g, b, a in rgba.getdata()
            ])
            destination.parent.mkdir(parents=True, exist_ok=True)
            rgba.save(destination, format="PNG")
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_folder", type=Path, help="Source folder (searched recursively)")
    parser.add_argument("output_folder", type=Path, help="Destination folder outside the source")
    args = parser.parse_args()
    try:
        count = remove_sprite_color(args.input_folder, args.output_folder)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Processed {count} PNG files into {args.output_folder}")


if __name__ == "__main__":
    main()
