import hashlib
import json
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

from tools import urban_skins_generate as urban


ROOT = Path(__file__).resolve().parents[1]


class UrbanSkinCatalogTests(unittest.TestCase):
    def test_catalog_covers_three_packs_and_deterministic_variants(self):
        self.assertEqual(
            set(urban.PACKS),
            {"rust-long-drive", "urban-hotel-tower", "cold-marine-civic"},
        )
        for pack in urban.PACKS:
            self.assertEqual(len(urban.materials_for_pack(pack)), 7)
        self.assertEqual(len(urban.MATERIALS), 21)
        self.assertEqual([item["id"] for item in urban.VARIANTS], ["fresh", "weathered", "derelict"])

    def test_procedural_tiles_are_repeatable_seamless_and_distinct(self):
        for spec in urban.MATERIALS:
            variant_hashes = set()
            for variant in urban.VARIANTS:
                with self.subTest(material=spec.name, variant=variant["id"]):
                    image = urban.render_procedural_tile(spec, variant, size=64)
                    self.assertEqual(image.size, (64, 64))
                    self.assertEqual(image.mode, "RGB")
                    pixels = np.asarray(image)
                    np.testing.assert_array_equal(pixels[0, :, :], pixels[-1, :, :])
                    np.testing.assert_array_equal(pixels[:, 0, :], pixels[:, -1, :])
                    variant_hashes.add(hashlib.sha256(image.tobytes()).hexdigest())
                    repeated = urban.render_procedural_tile(spec, variant, size=64)
                    self.assertEqual(image.tobytes(), repeated.tobytes())
            self.assertEqual(len(variant_hashes), 3, spec.name)

    def test_validate_tile_rejects_wrong_dimensions_and_seams(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".zwork", prefix="urban-skins-test-") as temp:
            root = Path(temp)
            spec = urban.MATERIALS[0]
            variant = urban.VARIANTS[0]
            good = root / "good.png"
            urban.render_procedural_tile(spec, variant, size=64).save(good)
            self.assertEqual(urban.validate_tile(good, expected_size=64)["opposite_edge_max"], 0)

            wrong_size = root / "wrong-size.png"
            Image.new("RGB", (32, 64), (20, 30, 40)).save(wrong_size)
            with self.assertRaisesRegex(ValueError, "expected 64 x 64"):
                urban.validate_tile(wrong_size, expected_size=64)

            bad_seam = root / "bad-seam.png"
            pixels = np.asarray(urban.render_procedural_tile(spec, variant, size=64)).copy()
            pixels[0, 0] = [255, 0, 255]
            Image.fromarray(pixels, "RGB").save(bad_seam)
            with self.assertRaisesRegex(ValueError, "opposite edges differ"):
                urban.validate_tile(bad_seam, expected_size=64)


class UrbanSkinDeliveryTests(unittest.TestCase):
    def test_all_shipped_sources_tiles_and_receipts_have_procedural_provenance(self):
        records = []
        for pack in urban.PACKS:
            manifest_path = urban.TILE_ROOT / pack / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            self.assertEqual(manifest["generation_method"], "procedural")
            self.assertFalse(manifest["lora_generation"])
            self.assertEqual(manifest["sampler"], "nearest")
            self.assertEqual(manifest["wrap"], "REPEAT")
            self.assertEqual(manifest["texel_density_px_per_m"], 512)
            self.assertEqual(len(manifest["textures"]), 21)
            records.extend(manifest["textures"])

        self.assertEqual(len(records), 63)
        for record in records:
            with self.subTest(tile=record["output"]):
                self.assertEqual(record["generation_method"], "procedural")
                self.assertFalse(record["lora_generation"])
                self.assertIsNone(record["lora"])
                self.assertIsNone(record["prompt"])
                self.assertEqual(record["baked_features"], [])
                tile = ROOT / record["path"]
                source = ROOT / record["source"]
                receipt_path = ROOT / record["source_receipt"]
                self.assertTrue(tile.is_file())
                self.assertTrue(source.is_file())
                self.assertTrue(receipt_path.is_file())
                self.assertEqual(urban.sha256_file(tile), record["sha256"])
                self.assertEqual(urban.sha256_file(source), record["source_sha256"])
                self.assertEqual(urban.sha256_file(receipt_path), record["source_receipt_sha256"])
                self.assertEqual(urban.validate_tile(tile)["size"], 512)
                receipt = json.loads(receipt_path.read_text())
                self.assertEqual(receipt["generation_method"], "procedural")
                self.assertFalse(receipt["lora_generation"])
                self.assertFalse(receipt["lora_status"]["ready"])

    def test_material_bindings_preserve_position_bytes_bounds_and_sockets(self):
        matrix = json.loads((urban.DELIVERY_ROOT / "compatibility-matrix.json").read_text())
        rows = matrix["rows"]
        self.assertEqual(len(rows), 18)
        grouped = defaultdict(list)
        for row in rows:
            grouped[row["family"]].append(row)
            source = ROOT / row["source_glb"]
            inspected = urban.inspect_glb_positions(source)
            self.assertEqual(row["position_sha256"], inspected["position_sha256"])
            self.assertEqual(row["bounds_gltf"], inspected["bounds_gltf"])
            self.assertEqual(row["source_glb_sha256"], urban.sha256_file(source))
            self.assertTrue(row["material_only"])
            self.assertTrue((ROOT / row["binding"]).is_file())

        self.assertEqual(set(grouped), {"shack", "house", "shop", "warehouse", "hotel", "bridge"})
        for family, family_rows in grouped.items():
            with self.subTest(family=family):
                self.assertEqual(len(family_rows), 3)
                self.assertEqual(len({row["position_sha256"] for row in family_rows}), 1)
                self.assertEqual(len({json.dumps(row["bounds_gltf"], sort_keys=True) for row in family_rows}), 1)
                self.assertEqual(len({row["socket_type"] for row in family_rows}), 1)
                self.assertEqual(len({row["source_glb_sha256"] for row in family_rows}), 1)

        gate = json.loads((urban.DELIVERY_ROOT / "material-only-gate.json").read_text())
        self.assertEqual(gate["status"], "PASS")
        self.assertEqual(gate["binding_count"], 18)
        self.assertEqual(gate["generated_glb_count"], 0)
        self.assertFalse(gate["existing_glbs_modified"])
        self.assertEqual(list(urban.DELIVERY_ROOT.rglob("*.glb")), [])

    def test_receipt_reports_no_real_lora_generation(self):
        delivery = json.loads((urban.DELIVERY_ROOT / "manifest.json").read_text())
        self.assertEqual(delivery["work_order"], "WO-C12-012")
        self.assertEqual(delivery["generation_method"], "procedural")
        self.assertFalse(delivery["lora_generation"])
        self.assertFalse(delivery["lora_status"]["ready"])
        self.assertEqual(delivery["texture_count"], 63)
        self.assertEqual(delivery["binding_count"], 18)
        self.assertEqual(delivery["validation"]["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
