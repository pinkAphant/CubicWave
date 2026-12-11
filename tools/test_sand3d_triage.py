import json
import tempfile
import unittest
from pathlib import Path

from tools import sand3d_triage as triage


class Sand3DTriageTests(unittest.TestCase):
    def test_append_only_history_and_latest_untriaged_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "triage.jsonl"
            kept = triage.make_triage_record("chair_v1", "keep", "good silhouette", timestamp="2026-01-01T00:00:00+00:00")
            cleared = triage.make_triage_record("chair_v1", "untriaged", timestamp="2026-01-02T00:00:00+00:00")
            triage.append_triage_records(path, [kept])
            triage.append_triage_records(path, [cleared])

            records = triage.load_triage_records(path)
            self.assertEqual([record["state"] for record in records], ["keep", "untriaged"])
            self.assertEqual(triage.latest_triage(records)["chair_v1"]["state"], "untriaged")
            self.assertEqual(records[0]["request"], "library_candidate")

    def test_related_assets_use_category_or_stable_id_family(self):
        metadata = {
            "chair_lobby_v1": {"category": "seating"},
            "chair_lobby_v2": {"category": "seating"},
            "chair_desk": {"category": "seating"},
            "table_lobby": {"category": "tables"},
            "renamed_chair": {"category": "other", "stable_id": "chair_lobby"},
        }
        self.assertEqual(
            triage.related_asset_ids("chair_lobby_v1", metadata, "Same ID family"),
            ["chair_lobby_v2", "renamed_chair"],
        )
        self.assertEqual(
            triage.related_asset_ids("chair_lobby_v1", metadata, "Same category"),
            ["chair_desk", "chair_lobby_v2"],
        )

    def test_kept_manifest_uses_latest_state_and_preserves_provenance(self):
        records = [
            triage.make_triage_record(
                "clock_v1", "keep", "human approved", source="source/clock_v1.py", glb="source/clock_v1.glb",
                meta={"category": "clocks", "reward": 0.42, "prompt": "oak clock", "breakdown": {"exec": 1.0}},
                timestamp="2026-01-01T00:00:00+00:00",
            ),
            triage.make_triage_record("clock_v2", "keep", timestamp="2026-01-01T00:00:00+00:00"),
            triage.make_triage_record("clock_v2", "regenerate", timestamp="2026-01-02T00:00:00+00:00"),
        ]
        manifest = triage.build_kept_manifest(
            records, {"clock_v1": {"reward": 0.42}}, {"clock_v1": "source/clock_v1.py"}, {"clock_v1": "source/clock_v1.glb"},
            exported_at="2026-01-03T00:00:00+00:00",
        )
        self.assertEqual(len(manifest["assets"]), 1)
        asset = manifest["assets"][0]
        self.assertEqual(asset["asset_id"], "clock_v1")
        self.assertEqual(asset["reason"], "human approved")
        self.assertEqual(asset["reward"], 0.42)
        self.assertEqual(asset["source"], "source/clock_v1.py")
        self.assertEqual(asset["glb"], "source/clock_v1.glb")
        self.assertIn("not an import", manifest["description"])

    def test_record_validation_and_jsonl_durability(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "triage.jsonl"
            with self.assertRaises(ValueError):
                triage.make_triage_record("", "keep")
            with self.assertRaises(ValueError):
                triage.make_triage_record("clock", "accepted")
            record = triage.make_triage_record("clock", "regenerate", "new variant")
            triage.append_triage_records(path, [record])
            raw = path.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(raw), 1)
            self.assertEqual(json.loads(raw[0])["request"], "regeneration_queued")


if __name__ == "__main__":
    unittest.main()
