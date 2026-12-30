#!/usr/bin/env python3
"""Batch-converts all 3,057 standalone CubicWave `sand3d` (.py) programs to `@khr3/cad@0.31.0`
`KhrCadDocument` JSON using `D:\\CubicWave\\tools\\kolmo_khr3_swarm\\sand3d_to_khr3.py` (READ-ONLY).

- Reuses pre-converted `.cad.json` documents from `D:\\AI\\kolmo_swarm\\converted_cad_docs\\` when present
  (verifying identical source stem) and converts all remaining programs in ~8 seconds.
- Quarantines non-analytic 3D boolean CSG assets loudly (`status == "quarantined_csg"`) with zero silent drops.
- Extracts natural-language briefs from Python module docstrings and `D:\\CubicWave\\sand3d\\queue.json`.
- Writes outputs ONLY inside `D:\\khr3-dataset\\data_kolmo_v1\\.cache\\`.
"""
from __future__ import annotations

import argparse
import ast
import collections
import json
import pathlib
import re
import sys
import time
from typing import Any

SWARM_TOOLS_DIR = pathlib.Path(r"D:\CubicWave\tools\kolmo_khr3_swarm")
if str(SWARM_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(SWARM_TOOLS_DIR))

from sand3d_to_khr3 import _is_standalone_asset_py, convert_sand3d_source  # type: ignore


CORPORA = (
    ("sand3d/programs", pathlib.Path(r"D:\CubicWave\sand3d\programs")),
    ("out_sand3d_mashup", pathlib.Path(r"D:\CubicWave\out_sand3d_mashup")),
    ("out_sand3d_hf", pathlib.Path(r"D:\CubicWave\out_sand3d_hf")),
)

EXISTING_CACHE_DIR = pathlib.Path(r"D:\AI\kolmo_swarm\converted_cad_docs")
QUEUE_JSON_PATH = pathlib.Path(r"D:\CubicWave\sand3d\queue.json")


def load_queue_descriptions() -> dict[str, dict[str, Any]]:
    if not QUEUE_JSON_PATH.exists():
        return {}
    try:
        raw = json.loads(QUEUE_JSON_PATH.read_text(encoding="utf-8"))
        items = raw.get("pieces", raw.get("items", raw)) if isinstance(raw, dict) else raw
        out: dict[str, dict[str, Any]] = {}
        if isinstance(items, list):
            for it in items:
                if isinstance(it, dict) and it.get("id"):
                    out[str(it["id"])] = it
        return out
    except Exception:
        return {}


def extract_brief_and_category(stem: str, corpus: str, rel_path: str, src: str, queue_map: dict[str, dict[str, Any]]) -> tuple[str, str, str]:
    doc_line = ""
    try:
        tree = ast.parse(src)
        ds = ast.get_docstring(tree)
        if ds:
            first_para = ds.strip().split("\n\n")[0].replace("\n", " ").strip()
            # Strip leading `<stem> — ` prefix if present
            first_para = re.sub(rf"^{re.escape(stem)}\s*[-—:]\s*", "", first_para)
            doc_line = first_para[:280]
    except Exception:
        pass

    q_meta = queue_map.get(stem, {})
    if not doc_line:
        doc_line = str(q_meta.get("description") or q_meta.get("prompt") or q_meta.get("title") or "")
    if not doc_line:
        doc_line = stem.replace("_", " ").strip().capitalize()

    rel_lower = rel_path.lower().replace("\\", "/")
    stem_lower = stem.lower()
    if "armory" in rel_lower or stem_lower.startswith(("armory_", "weapon_", "gun_", "rifle_", "pistol_")):
        domain, category = "launcher", "armory"
    elif "garage" in rel_lower or stem_lower.startswith(("garage_", "car_", "truck_", "sedan_", "vehicle_")):
        domain, category = "car", "vehicles"
    elif "melee" in rel_lower or stem_lower.startswith(("melee_", "sword_", "axe_", "blade_")):
        domain, category = "melee", "equipment"
    elif stem_lower.startswith("c12_") or "c12" in rel_lower:
        domain, category = "c12", "architecture"
    elif any(k in stem_lower for k in ("boat", "dock", "pier", "marina", "buoy", "kayak", "canoe", "ship", "raft")):
        domain, category = "boat", "marine"
    elif any(k in stem_lower for k in ("heli", "plane", "drone", "glider", "airship", "rotor", "jet", "biplane")):
        domain, category = "heli", "aviation"
    elif any(k in stem_lower for k in ("tree", "pine", "oak", "birch", "bush", "shrub", "fern", "cactus", "palm", "planter", "hedge")):
        domain, category = "foliage", "nature"
    elif any(k in stem_lower for k in ("dumpster", "trash", "barrel", "crate", "scrap", "pallet", "cone", "barrier", "hydrant", "sign", "junk")):
        domain, category = "junk", "roadside_props"
    else:
        domain = "prop"
        category = str(q_meta.get("category") or ("mashup_props" if "mashup" in corpus else "props"))

    return doc_line, domain, category


def round_floats(obj: Any) -> Any:
    if isinstance(obj, float):
        r = round(obj, 6)
        return int(r) if r == int(r) else r
    if isinstance(obj, list):
        return [round_floats(x) for x in obj]
    if isinstance(obj, dict):
        return {k: round_floats(v) for k, v in obj.items()}
    return obj


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--out-dir",
        default=r"D:\khr3-dataset\data_kolmo_v1\.cache",
        help="Output cache directory inside D:\\khr3-dataset",
    )
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    jsonl_path = out_dir / "cubicwave_sand3d_lowered.jsonl"
    report_path = out_dir / "cubicwave_sand3d_report.json"

    queue_map = load_queue_descriptions()

    # Map any pre-cached non-Sandflow .cad.json files in D:\AI\kolmo_swarm\converted_cad_docs
    pre_cached: dict[str, pathlib.Path] = {}
    if EXISTING_CACHE_DIR.exists():
        for cf in EXISTING_CACHE_DIR.glob("*.cad.json"):
            stem = cf.name[: -len(".cad.json")]
            if not stem.startswith("sf_"):
                pre_cached[stem] = cf

    t0 = time.perf_counter()
    by_corpus: dict[str, dict[str, int]] = {}
    quarantined_items: list[dict[str, Any]] = []
    runtime_error_items: list[dict[str, Any]] = []
    quarantined_ops_counter: collections.Counter[str] = collections.Counter()

    seen_stems: dict[str, str] = {}
    duplicate_mirrored_stems: list[dict[str, str]] = []
    reused_from_ai_cache = 0
    freshly_converted = 0
    total_attempted = 0
    total_lowered_raw = 0
    unique_emitted = 0

    with jsonl_path.open("w", encoding="utf-8") as out_f:
        for corpus_tag, root_dir in CORPORA:
            by_corpus[corpus_tag] = {
                "attempted": 0,
                "lowered_ok": 0,
                "deduplicated_unique": 0,
                "mirrored_duplicate_skipped": 0,
                "quarantined_csg": 0,
                "runtime_errors": 0,
            }
            if not root_dir.exists():
                continue
            py_files = sorted(f for f in root_dir.rglob("*.py") if _is_standalone_asset_py(f))
            for f in py_files:
                total_attempted += 1
                by_corpus[corpus_tag]["attempted"] += 1
                stem = f.stem
                src = f.read_text(encoding="utf-8", errors="ignore")
                rel_path = str(f.relative_to(root_dir))
                brief, domain, category = extract_brief_and_category(stem, corpus_tag, rel_path, src, queue_map)

                doc_obj: dict[str, Any] | None = None
                if stem in pre_cached:
                    try:
                        doc_obj = json.loads(pre_cached[stem].read_text(encoding="utf-8"))
                        reused_from_ai_cache += 1
                    except Exception:
                        doc_obj = None

                if doc_obj is None:
                    dom_arg = "firearm" if domain == "launcher" else ("vehicle" if domain == "car" else ("c12" if domain == "c12" else "auto"))
                    res = convert_sand3d_source(
                        src,
                        asset_name=stem,
                        entry=None,
                        source_path=str(f),
                        domain=dom_arg,
                        auto_ground=False,
                    )
                    if res["ok"]:
                        doc_obj = res["document"]
                        freshly_converted += 1
                    elif res.get("status") == "quarantined_csg":
                        by_corpus[corpus_tag]["quarantined_csg"] += 1
                        q_ops = res.get("quarantined_ops", [])
                        for op in q_ops:
                            quarantined_ops_counter[op] += 1
                        quarantined_items.append({
                            "id": stem,
                            "corpus": corpus_tag,
                            "relPath": rel_path,
                            "quarantinedOps": q_ops,
                            "reason": res.get("error", ""),
                        })
                        continue
                    else:
                        by_corpus[corpus_tag]["runtime_errors"] += 1
                        runtime_error_items.append({
                            "id": stem,
                            "corpus": corpus_tag,
                            "relPath": rel_path,
                            "error": res.get("error", ""),
                        })
                        continue

                total_lowered_raw += 1
                by_corpus[corpus_tag]["lowered_ok"] += 1

                if stem in seen_stems:
                    by_corpus[corpus_tag]["mirrored_duplicate_skipped"] += 1
                    duplicate_mirrored_stems.append({
                        "id": stem,
                        "keptFrom": seen_stems[stem],
                        "skippedFrom": corpus_tag,
                    })
                    continue

                seen_stems[stem] = corpus_tag
                by_corpus[corpus_tag]["deduplicated_unique"] += 1
                unique_emitted += 1

                compact_doc = round_floats(doc_obj)
                record = {
                    "id": stem,
                    "baseAssetId": stem,
                    "corpus": corpus_tag,
                    "relPath": rel_path,
                    "domain": domain,
                    "category": category,
                    "brief": brief,
                    "doc": compact_doc,
                }
                out_f.write(json.dumps(record, separators=(",", ":")) + "\n")

    wall_sec = round(time.perf_counter() - t0, 3)
    report = {
        "totalCubicWaveProgramsAttempted": total_attempted,
        "totalLoweredOkRaw": total_lowered_raw,
        "uniqueDeduplicatedLowered": unique_emitted,
        "mirroredDuplicateStemsSkipped": len(duplicate_mirrored_stems),
        "reusedFromAiKolmoSwarmCache": reused_from_ai_cache,
        "freshlyConvertedInBatch": freshly_converted,
        "quarantinedCsgCount": len(quarantined_items),
        "runtimeErrorCount": len(runtime_error_items),
        "quarantinedOpsBreakdown": dict(quarantined_ops_counter.most_common()),
        "wallSeconds": wall_sec,
        "throughputAssetsPerSec": round(total_attempted / max(1e-6, wall_sec), 1),
        "byCorpus": by_corpus,
        "duplicateMirroredStems": duplicate_mirrored_stems,
        "quarantinedCsg": quarantined_items,
        "runtimeErrors": runtime_error_items,
    }
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    headline = {k: v for k, v in report.items() if k not in ("quarantinedCsg", "duplicateMirroredStems")}
    print(json.dumps(headline, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
