import json
import tempfile
import unittest
from pathlib import Path

from tools import arena_server


class ArenaServerTests(unittest.TestCase):
    def test_scan_vote_export_and_style_studio_sync(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            night = root / "night_factory"
            raw_p = night / "normal" / "vehicle" / "c01_normal_veh_cop.png"
            rgb_p = night / "normal_rgb555" / "vehicle" / "c01_normal_veh_cop_rgb555.png"
            rec_p = night / "receipts" / "c01_normal_veh_cop.json"
            raw_p.parent.mkdir(parents=True)
            rgb_p.parent.mkdir(parents=True)
            rec_p.parent.mkdir(parents=True)
            raw_p.write_bytes(b"\x89PNG\r\n\x1a\nraw")
            rgb_p.write_bytes(b"\x89PNG\r\n\x1a\nrgb")

            # Use paths relative to arena_server.ROOT by pointing rel_str inside ROOT temporarily,
            # or test via real night_factory if present.
            items = arena_server.scan_items()
            self.assertGreaterEqual(len(items), 10)

            votes_file = root / "votes.json"
            first_car = next(i for i in items if i["deck"] == "cars")
            arena_server.save_votes({first_car["id"]: {"vote": "superlike", "caption": "Custom crusty cop car"}}, votes_file)

            out_r2 = root / "round2"
            res = arena_server.export_round2_datasets(
                include_round1=False,
                only_superlikes=True,
                votes_path=votes_file,
                out_root=out_r2,
            )
            self.assertEqual(res["decks"]["cars"]["voted_winners"], 1)
            txt_files = list((out_r2 / "cars").glob("*.txt"))
            self.assertEqual(len(txt_files), 1)
            self.assertEqual(txt_files[0].read_text().strip(), "Custom crusty cop car")
            self.assertTrue((out_r2 / "kolmogorov-vehicle-round2.zip").is_file())

            studio = root / "studio_data"
            sync_res = arena_server.sync_to_style_studio(votes_path=votes_file, studio_data=studio)
            self.assertEqual(sync_res["added"], 1)
            cards = json.loads((studio / "cards.json").read_text())
            self.assertEqual(cards[0]["deck"], "cars")
            self.assertEqual(cards[0]["status"], "superlike")


if __name__ == "__main__":
    unittest.main()
