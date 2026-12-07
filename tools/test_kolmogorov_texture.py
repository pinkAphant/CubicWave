import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tools.kolmogorov_texture import make_tile


ROOT = Path(__file__).resolve().parents[1]


class KolmogorovTextureTests(unittest.TestCase):
    def test_make_tile_outputs_square_seamless_point_sampled_material(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".zwork") as temp:
            root = Path(temp)
            source = root / "source.png"
            output = root / "sandstone.png"
            Image.new("RGB", (32, 48), (30, 160, 140)).save(source)
            record = make_tile(
                source,
                output,
                size=64,
                provenance={"lora": "kolmogorov_architecture.safetensors", "seed": 12015},
            )

            with Image.open(output) as image:
                self.assertEqual(image.size, (64, 64))
                self.assertEqual(image.mode, "RGB")
                pixels = image.load()
                for i in range(64):
                    self.assertEqual(pixels[0, i], pixels[63, i])
                    self.assertEqual(pixels[i, 0], pixels[i, 63])

            self.assertEqual(record["size"], 64)
            self.assertEqual(record["sampler"], "nearest")
            self.assertEqual(record["wrap"], "REPEAT")
            self.assertEqual(record["lora"], "kolmogorov_architecture.safetensors")
            self.assertEqual(record["seed"], 12015)
            self.assertEqual(record["texel_density"], "512 px per metre")
            manifest = json.loads((root / "manifest.json").read_text())
            self.assertEqual(manifest["textures"][0]["output"], "sandstone.png")

    def test_make_tile_rejects_invalid_dimensions(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".zwork") as temp:
            root = Path(temp)
            source = root / "source.png"
            Image.new("RGB", (16, 16)).save(source)
            with self.assertRaisesRegex(ValueError, "even number between 64 and 2048"):
                make_tile(source, root / "bad.png", size=18)

    def test_make_tile_rejects_empty_provenance_source(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".zwork") as temp:
            with self.assertRaises(FileNotFoundError):
                make_tile(Path(temp) / "missing.png", Path(temp) / "tile.png")


if __name__ == "__main__":
    unittest.main()
