#!/usr/bin/env python3
"""Resumable Metropolis 3D Factory & Pilot Supervisor for `cubicwave-sand3d` (7B v4).

Drives `docs/metropolis-work-orders/master_queue.jsonl` (1,147 items) against Ollama OpenAI API
(`http://127.0.0.1:11434/v1` locally on Windows 4070S, or `http://<WIN_IP>:11434/v1` from Mac),
verifying every piece through `tools/kolmogorov_mini3d.py`'s 6 physical honesty + Khronos gates.

Examples:
  # Stratified 15-piece Pilot Wave (3 items from each of the 5 catalogs, mixing static + articulated):
  .venv-sand3d\\Scripts\\python.exe tools/run_metropolis_factory.py --pilot 15

  # Full unattended 854-item 7b-auto wave (resumable):
  .venv-sand3d\\Scripts\\python.exe tools/run_metropolis_factory.py --tier 7b-auto
"""

from __future__ import annotations

import argparse
import collections
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE_PATH = ROOT / "docs" / "metropolis-work-orders" / "master_queue.jsonl"
OUT_DIR = ROOT / "out_sand3d_hf"
HERO_LOG = OUT_DIR / "failed_for_hero_queue.jsonl"
STATUS_FILE = OUT_DIR / "factory_status.json"

CATALOG_PREFIXES = (
    ("01_arch_roads", {"c12_architecture", "c12_stairs", "c12_porches_windows", "c12_cobblestone_roads", "c12_skatepark"}),
    ("02_civic_wild", {"monuments", "statues", "fences_containers_smashables", "trash_rural_camp", "wildlife"}),
    ("03_residential", {"living_room", "bedroom_and_bedding", "bathroom", "kitchen_and_dining", "blinds_and_plants"}),
    ("04_clutter_music", {"kitchenware_clutter", "tech_gaming_office", "plushies_decor_holiday", "musical_instruments"}),
    ("05_commercial", {"retail_bodega", "food_diner_bar", "civic_services_office", "auto_garage", "industrial_warehouse"}),
)


def select_pilot_wave(items: list[dict], total: int, done_ids: set[str]) -> list[dict]:
    """Pick a balanced stratified sample across all 5 catalogs (including articulated joint items)."""
    per_cat = max(1, total // len(CATALOG_PREFIXES))
    picked: list[dict] = []
    used: set[str] = set()
    for _, cats in CATALOG_PREFIXES:
        pool = [it for it in items if it.get("category") in cats and it["id"] not in done_ids]
        jointed = [it for it in pool if it.get("joints")]
        static = [it for it in pool if not it.get("joints")]
        # Mix articulated + static in every catalog
        sub: list[dict] = []
        while len(sub) < per_cat and (jointed or static):
            if jointed and (len(sub) % 2 == 0 or not static):
                sub.append(jointed.pop(0))
            elif static:
                sub.append(static.pop(0))
        for s in sub:
            if s["id"] not in used:
                picked.append(s)
                used.add(s["id"])
    for it in items:
        if len(picked) >= total:
            break
        if it["id"] not in done_ids and it["id"] not in used:
            picked.append(it)
            used.add(it["id"])
    return picked[:total]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--api-base", default=os.environ.get("OLLAMA_API_BASE", "http://127.0.0.1:11434/v1"))
    ap.add_argument("--model", default="cubicwave-sand3d")
    ap.add_argument("--tier", default="7b-auto", choices=["7b-auto", "hero-gemini", "all"])
    ap.add_argument("--category", default="", help="Optional comma-separated category filter")
    ap.add_argument("--only", default="", help="Optional comma-separated piece IDs")
    ap.add_argument("--pilot", type=int, default=0, help="Run a stratified N-piece Pilot Wave across all 5 catalogs")
    ap.add_argument("--limit", type=int, default=0, help="Max new items to process in this run (0 = all)")
    ap.add_argument("--retries", type=int, default=3, help="Repair retries after initial attempt (default 3 = 4 max)")
    ap.add_argument("--shots", type=int, default=0, help="Verified CubicWave few-shot examples retrieved per prompt (0 = SFT zero-shot)")
    ap.add_argument("--sft-system", action="store_true", default=True, help="Use training-time LORA_SFT_SYSTEM prompt")
    ap.add_argument("--dims-tol-mm", type=float, default=150.0, help="Envelope tolerance in mm for hardware/trim protrusions (0 = skip hard dims gate, keep in prompt)")
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    failed_ids: set[str] = set()
    if HERO_LOG.exists():
        for line in HERO_LOG.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    failed_ids.add(json.loads(line)["id"])
                except Exception:
                    pass

    all_items = [json.loads(l) for l in QUEUE_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.only:
        wanted = {x.strip() for x in args.only.split(",") if x.strip()}
        items = [it for it in all_items if it["id"] in wanted]
    else:
        items = [it for it in all_items if args.tier == "all" or it.get("tier") == args.tier]
        if args.category:
            cats = {x.strip() for x in args.category.split(",") if x.strip()}
            items = [it for it in items if it.get("category") in cats]

    done_ids = {
        it["id"]
        for it in items
        if ((OUT_DIR / f"{it['id']}.glb").exists() and (OUT_DIR / f"{it['id']}.glb").stat().st_size > 0)
        or (it["id"] in failed_ids and not args.only)
    }

    if args.pilot > 0:
        work = select_pilot_wave(items, args.pilot, done_ids)
    else:
        work = [it for it in items if it["id"] not in done_ids]
        if args.limit > 0:
            work = work[: args.limit]

    py_bin = sys.executable
    passed = pass_at_1 = repaired = failed = 0
    tok_rates: list[float] = []
    stage_counts: collections.Counter[str] = collections.Counter()
    t_start = time.monotonic()

    print(
        f"[factory] Queue={len(items)} (already_done={len(done_ids)}, this_run={len(work)}) "
        f"| model={args.model} @ {args.api_base}",
        flush=True,
    )

    for idx, it in enumerate(work, 1):
        pid = it["id"]
        glb = OUT_DIR / f"{pid}.glb"
        cmd = [
            py_bin,
            str(ROOT / "tools" / "kolmogorov_mini3d.py"),
            "generate",
            "--api-base",
            args.api_base,
            "--model",
            args.model,
            *(["--sft-system"] if args.sft_system else []),
            "--shots",
            str(args.shots),
            "--retries",
            str(args.retries),
            "--temp",
            "0.2",
            "--rep-penalty",
            "1.0",
            "--out-dir",
            str(OUT_DIR),
            "--id",
            pid,
            "--prompt",
            it["prompt"],
        ]
        # Pass dims_mm into --dims only when dims_tol_mm > 0 and it isn't a 3000^3 C12 bay placeholder on a thin beam/post
        if it.get("dims_mm") and args.dims_tol_mm > 0:
            d_mm = it["dims_mm"]
            is_open_bay = (d_mm == [3000, 3000, 3000] and any(k in pid for k in ("beam", "post", "column", "arch")))
            if not is_open_bay:
                cmd += ["--dims", ",".join(str(x) for x in d_mm), "--dims-tol-mm", str(args.dims_tol_mm)]
        if it.get("joints"):
            cmd += ["--joints", ",".join(it["joints"])]

        t0 = time.monotonic()
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        dt = round(time.monotonic() - t0, 1)

        rec_path = OUT_DIR / "receipts" / f"{pid}.json"
        rec = json.loads(rec_path.read_text(encoding="utf-8")) if rec_path.exists() else {}
        att_list = rec.get("attempts") or []
        n_att = len(att_list)
        for a in att_list:
            if a.get("tok_per_sec"):
                tok_rates.append(float(a["tok_per_sec"]))
        chk = rec.get("check") or {}

        if proc.returncode == 0 and glb.exists() and glb.stat().st_size > 0:
            passed += 1
            if n_att == 1:
                pass_at_1 += 1
            else:
                repaired += 1
            tris = chk.get("tris", "?")
            j_info = f" joints={chk.get('joints')}" if it.get("joints") else ""
            rate = passed / max(1, passed + failed) * 100.0
            print(
                f"[{idx}/{len(work)}] PASS {pid} ({it['category']}, att={n_att}, {tris} tris{j_info}, {dt}s) "
                f"| pass={passed} (p@1={pass_at_1}, rep={repaired}) fail={failed} ({rate:.1f}%)",
                flush=True,
            )
        else:
            failed += 1
            st_name = chk.get("stage", "process_error")
            stage_counts[st_name] += 1
            probs = chk.get("problems") or [(proc.stderr or proc.stdout)[-400:]]
            entry = {
                "id": pid,
                "category": it.get("category"),
                "tier": it.get("tier"),
                "dims_mm": it.get("dims_mm"),
                "joints": it.get("joints", []),
                "tri_budget": it.get("tri_budget"),
                "prompt": it.get("prompt"),
                "attempts": n_att,
                "stage": st_name,
                "problems": probs,
                "receipt_path": str(rec_path.relative_to(ROOT)) if rec_path.exists() else None,
                "elapsed_sec": dt,
                "logged_at": datetime.now(timezone.utc).isoformat(),
            }
            if not args.only:
                with HERO_LOG.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(entry) + "\n")
            rate = passed / max(1, passed + failed) * 100.0
            short_prob = str(probs[0]).splitlines()[0][:140] if probs else ""
            print(
                f"[{idx}/{len(work)}] FAIL->HERO {pid} ({it['category']}, {st_name}, {dt}s): {short_prob} "
                f"| pass={passed} fail={failed} ({rate:.1f}%)",
                flush=True,
            )

        avg_tps = round(sum(tok_rates) / len(tok_rates), 1) if tok_rates else 0.0
        STATUS_FILE.write_text(
            json.dumps(
                {
                    "updated_at": datetime.now(timezone.utc).isoformat(),
                    "processed_this_run": idx,
                    "target_this_run": len(work),
                    "passed": passed,
                    "pass_at_1": pass_at_1,
                    "repaired_pass": repaired,
                    "failed_to_hero": failed,
                    "pass_rate_pct": round(passed / max(1, passed + failed) * 100.0, 2),
                    "avg_tok_per_sec": avg_tps,
                    "fail_stages": dict(stage_counts),
                    "elapsed_min": round((time.monotonic() - t_start) / 60.0, 2),
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    mins = round((time.monotonic() - t_start) / 60.0, 2)
    avg_tps = round(sum(tok_rates) / len(tok_rates), 1) if tok_rates else 0.0
    print(
        f"[factory DONE] elapsed={mins}m | pass={passed}/{passed + failed} "
        f"(pass@1={pass_at_1}, repaired={repaired}) | fail->hero={failed} | avg_tok_s={avg_tps}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
