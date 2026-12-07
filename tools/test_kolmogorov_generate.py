import json
import tempfile
import unittest
from pathlib import Path

from tools import kolmogorov_generate as kg


ROOT = Path(__file__).resolve().parents[1]


class KolmogorovGenerateTests(unittest.TestCase):
    def test_subject_decks_route_to_their_paid_loras(self):
        self.assertEqual(kg.resolve_lora("world").name, "kolmogorov_architecture.safetensors")
        self.assertEqual(kg.resolve_lora("people").name, "kolmogorov_people.safetensors")
        self.assertEqual(kg.resolve_lora("cars").name, "kolmogorov_vehicles.safetensors")
        with self.assertRaisesRegex(ValueError, "world, people, cars"):
            kg.resolve_lora("unknown")

    def test_command_forces_local_krea_turbo_and_custom_lora(self):
        config = kg.load_presets()
        preset = kg.get_preset(config, "architecture")
        output = ROOT / "renders" / "kolmogorov" / "architecture.png"
        command = kg.build_command(config, preset, output)

        self.assertEqual(command[1:3], ["generate", "--local"])
        self.assertEqual(command[command.index("--model") + 1], "krea_2_turbo_q6p.ckpt")
        self.assertEqual(command[command.index("--steps") + 1], "8")
        self.assertEqual(command[command.index("--cfg") + 1], "1")
        self.assertEqual(command[command.index("--width") + 1], "1024")
        self.assertEqual(command[command.index("--height") + 1], "1024")
        self.assertEqual(command[command.index("--output") + 1], str(output.resolve()))
        override = json.loads(command[command.index("--config-json") + 1])
        self.assertEqual(override["loras"][0]["file"], "kolmogorov_architecture.ckpt")
        self.assertEqual(override["loras"][0]["version"], "krea_2")
        self.assertEqual(override["loras"][0]["weight"], 0.85)

    def test_prompt_override_replaces_the_preset_prompt(self):
        config = kg.load_presets()
        preset = kg.get_preset(config, "vehicle")
        command = kg.build_command(config, preset, ROOT / "vehicle.png", prompt="A teal kei truck")
        self.assertEqual(command[command.index("--prompt") + 1], "A teal kei truck")

    def test_resolution_and_sampling_overrides(self):
        config = kg.load_presets()
        preset = kg.get_preset(config, "person")
        command = kg.build_command(
            config,
            preset,
            ROOT / "person_512.png",
            width=512,
            height=512,
            seed=99,
            steps=6,
            lora_weight=0.95,
        )
        self.assertEqual(command[command.index("--width") + 1], "512")
        self.assertEqual(command[command.index("--height") + 1], "512")
        self.assertEqual(command[command.index("--seed") + 1], "99")
        self.assertEqual(command[command.index("--steps") + 1], "6")
        override = json.loads(command[command.index("--config-json") + 1])
        self.assertEqual(override["loras"][0]["weight"], 0.95)

    def test_unknown_preset_lists_available_choices(self):
        config = kg.load_presets()
        with self.assertRaisesRegex(ValueError, "architecture"):
            kg.get_preset(config, "missing")

    def test_lora_links_point_at_the_paid_weights(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".zwork") as temp:
            root = Path(temp)
            models = root / "models"
            loras = root / "loras"
            loras.mkdir()
            source = loras / "kolmogorov_architecture.safetensors"
            source.write_bytes(b"paid-weight-fixture")
            linked = kg.link_loras(models, loras)
            self.assertEqual(linked, 1)
            self.assertTrue((models / source.name).is_symlink())
            self.assertEqual((models / source.name).read_bytes(), b"paid-weight-fixture")

    def test_sha256_receipt_hash_is_stable(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".zwork") as temp:
            path = Path(temp) / "image.png"
            path.write_bytes(b"cubicwave")
            self.assertEqual(
                kg.sha256_file(path),
                "55406fd90c37177ec6b11b3636da1b94a229a02446f70d8adb3ee1f50481e6f9",
            )

    def test_doctor_reports_required_companion_models(self):
        import io
        from contextlib import redirect_stdout

        stream = io.StringIO()
        with redirect_stdout(stream):
            status = kg._doctor(kg.load_presets())
        report = json.loads(stream.getvalue())
        self.assertIn("text_encoder", report["checks"])
        self.assertIn("vae", report["checks"])
        self.assertEqual(report["ready"], all(item["ready"] for item in report["checks"].values()))
        self.assertEqual(status, 0 if report["ready"] else 1)


if __name__ == "__main__":
    unittest.main()
