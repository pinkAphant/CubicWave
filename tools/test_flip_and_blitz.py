import json
import struct
import tempfile
import unittest
from pathlib import Path

from tools import flip_krea2_lora as flip
from tools import kolmogorov_blitz as blitz


def _make_dummy_safetensors(path: Path, keys: list[str], payload: bytes = b"\x01\x02\x03\x04") -> None:
    header: dict = {"__metadata__": {"base_model": "fal/krea-2"}}
    offset = 0
    for k in keys:
        header[k] = {"dtype": "BF16", "shape": [2, 1], "data_offsets": [offset, offset + len(payload)]}
        offset += len(payload)
    hbar = json.dumps(header, separators=(",", ":")).encode("utf-8")
    with path.open("wb") as f:
        f.write(struct.pack("<Q", len(hbar)))
        f.write(hbar)
        f.write(payload * len(keys))


class FlipAndBlitzTests(unittest.TestCase):
    def test_flip_preserves_exact_tensor_bytes_for_comfyui_and_diffusers(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "fal.safetensors"
            comfy = Path(tmp) / "comfy.safetensors"
            diff = Path(tmp) / "diff.safetensors"
            _make_dummy_safetensors(
                src,
                [
                    "base_model.model.blocks.0.attn.wq.lora_A.weight",
                    "base_model.model.blocks.0.mlp.up.lora_B.weight",
                ],
                payload=b"\xaa\xbb\xcc\xdd",
            )

            rep_c = flip.flip_safetensors(src, comfy, "comfyui")
            self.assertEqual(rep_c["remapped"], 2)
            hdr_c, off_c = flip.read_safetensors_header(comfy)
            self.assertIn("diffusion_model.blocks.0.attn.wq.lora_A.weight", hdr_c)
            self.assertEqual(comfy.read_bytes()[off_c:], b"\xaa\xbb\xcc\xdd" * 2)

            rep_d = flip.flip_safetensors(comfy, diff, "diffusers")
            self.assertEqual(rep_d["remapped"], 2)
            hdr_d, off_d = flip.read_safetensors_header(diff)
            self.assertIn("transformer.blocks.0.attn.wq.lora_A.weight", hdr_d)
            self.assertEqual(diff.read_bytes()[off_d:], b"\xaa\xbb\xcc\xdd" * 2)

    def test_blitz_manifest_expands_and_filters_cleanly(self):
        manifest = json.loads(blitz.MANIFEST_DEFAULT.read_text())
        all_jobs = blitz.expand_jobs(manifest, seeds_override=3, scale_override=1.25)
        self.assertEqual(len(all_jobs), len(manifest["jobs"]) * 3)
        self.assertTrue(all(j["lora_scale"] == 1.25 for j in all_jobs))

        only_taxi = blitz.expand_jobs(manifest, only_ids={"car_taxi_checker"}, seeds_override=1)
        self.assertEqual(len(only_taxi), 1)
        self.assertEqual(only_taxi[0]["deck"], "cars")
        self.assertIn("point-sampled pixel textures", only_taxi[0]["prompt"])


if __name__ == "__main__":
    unittest.main()
