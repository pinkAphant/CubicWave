import json
import sqlite3
import struct
import tempfile
import unittest
from pathlib import Path

from tools import build_night_manifest as bnm
from tools import flip_krea2_lora as flip
from tools import rgb555_dither as dither


class NightFactoryTests(unittest.TestCase):
    def test_manifest_cycles_cover_all_five_slots_and_both_modes(self):
        manifest = bnm.build_manifest()
        jobs = manifest["jobs"]
        self.assertGreaterEqual(manifest["stats"]["unique_vehicles"], 40)
        self.assertEqual(len(jobs), manifest["stats"]["cycles_per_mode"] * 5 * 2)

        first_five = [j["category"] for j in jobs[:5]]
        self.assertEqual(
            first_five,
            ["person", "crowd", "vehicle", "street_birdseye", "place_building"],
        )
        modes = {j["mode"] for j in jobs}
        self.assertEqual(modes, {"normal", "extra_dither_grungy"})
        place_jobs = [j for j in jobs if j["category"] == "place_building"]
        self.assertTrue(all("fake doors" in j["prompt"] or "open sliding barn doors" in j["prompt"] for j in place_jobs))

    def test_rgb555_dither_quantizes_to_32_channel_levels(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "gradient.png"
            dst = Path(tmp) / "dithered.png"
            w, h = 16, 16
            rgb = bytearray()
            for y in range(h):
                for x in range(w):
                    rgb.extend(((x * 17) & 0xFF, (y * 17) & 0xFF, ((x + y) * 8) & 0xFF))
            dither.write_rgb_png(src, w, h, rgb)
            dither.process_image(src, dst, pixel_step=2, dither_strength=18.0, bits_per_channel=5)

            ow, oh, out_rgb = dither.read_rgb_png(dst)
            self.assertEqual((ow, oh), (16, 16))
            valid_levels = {int(round((q * 255.0) / 31.0)) for q in range(32)}
            self.assertTrue(all(v in valid_levels for v in out_rgb))

    def test_drawthings_ckpt_conversion_leaves_source_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "tiny.safetensors"
            dst = Path(tmp) / "tiny.ckpt"
            # BF16 1.0 = 0x3F80, -2.0 = 0xC000
            raw_a = struct.pack("<2H", 0x3F80, 0xC000)
            raw_b = struct.pack("<2H", 0x3F80, 0x3F80)
            header = {
                "__metadata__": {"base_model": "fal/krea-2"},
                "base_model.model.first.lora_A.weight": {
                    "dtype": "BF16",
                    "shape": [1, 2],
                    "data_offsets": [0, 4],
                },
                "base_model.model.first.lora_B.weight": {
                    "dtype": "BF16",
                    "shape": [2, 1],
                    "data_offsets": [4, 8],
                },
            }
            hb = json.dumps(header, separators=(",", ":")).encode("utf-8")
            src_bytes = struct.pack("<Q", len(hb)) + hb + raw_a + raw_b
            src.write_bytes(src_bytes)

            rep = flip.convert_to_drawthings_ckpt(src, dst)
            self.assertEqual(src.read_bytes(), src_bytes)
            self.assertEqual(rep["sqlite_tensors"], 2)

            con = sqlite3.connect(str(dst))
            names = {r[0] for r in con.execute("SELECT name FROM tensors")}
            con.close()
            self.assertEqual(names, {"__dit__[t-img_in-0-0]__down__", "__dit__[t-img_in-0-0]__up__"})


if __name__ == "__main__":
    unittest.main()
