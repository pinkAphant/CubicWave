#!/usr/bin/env python3
"""Local regression for disconnected geometry in the v6 RLVR worker."""
from __future__ import annotations

import ast
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRAINER = ROOT / "tools" / "hf_train_sand3d_v6_rlvr.py"
sys.path.insert(0, str(ROOT / "tools"))
import grpo_reward_v6 as grpo


def worker_source() -> str:
    tree = ast.parse(TRAINER.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "_BPY_REWARD_SUBPROCESS"
            for target in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError("reward worker source not found")


class TestV6Connectivity(unittest.TestCase):
    def run_worker(self, code: str) -> dict:
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            script = work / "worker.py"
            payload = work / "payload.json"
            output = work / "output.json"
            script.write_text(worker_source(), encoding="utf-8")
            payload.write_text(json.dumps([{"code": code}]), encoding="utf-8")
            completed = subprocess.run(
                [sys.executable, str(script), str(ROOT), str(payload), str(output), "0", "0"],
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            return json.loads(output.read_text(encoding="utf-8"))[0]

    def test_disconnected_boxes_lose_connectivity_credit(self) -> None:
        result = self.run_worker(
            '''import sand3d as s3d
def build():
    left = s3d.material(s3d.box("left", 10, 10, 10), "plastic", "#222222")
    right = s3d.material(s3d.at(s3d.box("right", 10, 10, 10), x=100), "plastic", "#222222")
    return s3d.assembly("disconnected_pair", left, right)
'''
        )
        self.assertTrue(result["exec_ok"], result)
        self.assertTrue(
            any("disconnected" in problem for problem in result["problems"]),
            f"worker failed to report disconnected geometry: {result}",
        )
        scored = grpo.score_metrics_bundle(
            result,
            {"prompt": "two connected blocks", "joints": [], "tri_budget": 1000},
            "",
        )
        self.assertEqual(scored["breakdown"]["s3_connectivity_and_zfight"], 0.0)


if __name__ == "__main__":
    unittest.main()
