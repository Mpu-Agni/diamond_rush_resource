import tempfile
import unittest
from pathlib import Path

from PIL import Image

from remove_sprite_color import remove_sprite_color


class RemoveSpriteColorTests(unittest.TestCase):
    def test_recursive_conversion_preserves_other_pixels_and_source(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "input" / "nested"
            source.mkdir(parents=True)
            pixels = [(255, 0, 255, 255), (254, 0, 255, 255), (12, 34, 56, 70)]
            image = Image.new("RGBA", (3, 1))
            image.putdata(pixels)
            image.save(source / "sprite.PNG")
            (source / "data.sprite").write_text("unchanged")
            original = (source / "sprite.PNG").read_bytes()

            self.assertEqual(remove_sprite_color(root / "input", root / "output"), 1)
            with Image.open(root / "output" / "nested" / "sprite.PNG") as result:
                self.assertEqual(list(result.getdata()), [(255, 0, 255, 0), *pixels[1:]])
            self.assertEqual((source / "sprite.PNG").read_bytes(), original)
            self.assertFalse((root / "output" / "nested" / "data.sprite").exists())

    def test_rejects_missing_input_and_output_inside_input(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for source, destination in [(root / "missing", root / "output"),
                                        (root, root), (root, root / "output")]:
                with self.subTest(source=source, destination=destination):
                    with self.assertRaises(ValueError):
                        remove_sprite_color(source, destination)


if __name__ == "__main__":
    unittest.main()
