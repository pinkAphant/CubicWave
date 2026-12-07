#!/usr/bin/env python3
"""Build clean 2-stage SFT dataset (Stage-1 Sandflow API lock-in + Stage-2 CubicWave C12 + multi-turn repair).

Outputs to LoRAs/sand3d_mlx/data_v4/ and pushes to pifreak/cubicwave-sand3d-v4 (private).
"""
from __future__ import annotations

import ast
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import duckdb
from huggingface_hub import HfApi
import kolmogorov_mini3d as m3d

OUT_DIR = ROOT / "LoRAs" / "sand3d_mlx" / "data_v4"
HF_REPO = "pifreak/cubicwave-sand3d-v4"
SEED = 42

SANDFLOW_SOURCES = [
    ("articraft", "hf://datasets/Sandflow/sand3d-articraft/data/**/*.parquet", 2500),
    ("simready", "hf://datasets/Sandflow/sand3d-simready/data/**/*.parquet", 1800),
    ("objaverse", "hf://datasets/Sandflow/sand3d-objaverse/data/**/*.parquet", 2500),
    ("automate", "hf://datasets/Sandflow/sand3d-automate/data/**/*.parquet", 1200),
]

_MAIN_RE = re.compile(r'\n+if\s+__name__\s*==\s*["\']__main__["\']\s*:[\s\S]*$', re.MULTILINE)


def strip_main(code: str) -> str:
    return _MAIN_RE.sub("", code).rstrip() + "\n"


def is_valid_python(code: str) -> bool:
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False


def build_stage1_sandflow(max_chars: int = 7000) -> list[dict]:
    con = duckdb.connect()
    rows: list[dict] = []
    for name, pat, limit in SANDFLOW_SOURCES:
        print(f"[v4] fetching {limit} rows from Sandflow/sand3d-{name}...", flush=True)
        try:
            qrows = con.execute(
                """
                SELECT id, family, entry, n_joints, program
                FROM read_parquet(?)
                WHERE f_score >= 0.90
                  AND entry IS NOT NULL
                  AND length(program) BETWEEN 200 AND ?
                ORDER BY hash(id)
                LIMIT ?
                """,
                [pat, max_chars, limit],
            ).fetchall()
        except Exception as e:
            print(f"[v4] WARN {name} failed: {e}", flush=True)
            continue

        kept = 0
        for rid, fam, entry, nj, program in qrows:
            ename = str(entry or "").strip()
            if not ename or not ename.isidentifier():
                continue
            code = strip_main(str(program))
            if "def build(" not in code:
                code = code.rstrip() + f"\n\n\ndef build():\n    return {ename}()\n"
            if len(code) > max_chars + 200 or not is_valid_python(code):
                continue
            pid = f"sf_{name}_{ename}_{str(rid)[:6]}"
            pid = re.sub(r"[^a-zA-Z0-9_]+", "_", pid)
            desc = f"{fam or name}: {ename.replace('_', ' ')}"
            if nj and int(nj) > 0:
                desc += f" ({int(nj)} articulated joints)"
            user_msg = m3d.format_user_spec(pid, desc)
            rows.append(
                {
                    "messages": [
                        {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                        {"role": "user", "content": user_msg},
                        {"role": "assistant", "content": f"```python\n{code.rstrip()}\n```"},
                    ]
                }
            )
            kept += 1
        print(f"[v4]   kept {kept} AST-valid rows from {name}", flush=True)
    return rows


def make_repair_row(rec: dict, rng: random.Random) -> dict | None:
    """Synthesize a realistic (broken code + exact compiler traceback -> fixed code) repair conversation."""
    clean = strip_main(rec["code"])
    broken = None
    err = None

    # Pick a realistic mutation matching actual errors our 4B/7B models hit
    candidates = []
    if '"oak"' in clean or '"pine"' in clean or '"walnut"' in clean:
        for real_mat, fake_mat in [('"pine"', '"glulam_pine"'), ('"oak"', '"wood"'), ('"rock"', '"stone"'), ('"concrete"', '"brick"')]:
            if real_mat in clean:
                candidates.append((
                    clean.replace(real_mat, fake_mat, 1),
                    f"ValueError: material: no preset named {fake_mat}; the presets: oak, walnut, pine, birch, steel, brushed_steel, chrome, aluminium, brass, copper, painted_metal, plastic, glossy_plastic, rubber, glass, ceramic, fabric, velvet, leather, marble, concrete, bark, leaf, moss, grass, rock, soil, sand, water, snow, foam, smoke, fog, light",
                ))
    if "s3d.assembly(" in clean and "*parts)" in clean:
        candidates.append((
            clean.replace("*parts)", "parts)", 1),
            "TypeError: assembly: a solid or group is expected, not list (unpack with *parts)",
        ))
    if "s3d.at(" in clean and "z=0)" in clean:
        candidates.append((
            clean.replace("z=0)", "z=200)", 1),
            "world floor Y=0.2000 m (must be 0.000 m; seat base at z=0)",
        ))
    m_box = re.search(r"s3d\.box\(([^,\n]+),\s*([^,\n]+),\s*([^,\n]+),\s*([^)\n]+)\)", clean)
    if m_box:
        candidates.append((
            clean[:m_box.start()] + f"s3d.box({m_box.group(1)}, {m_box.group(2)}, {m_box.group(3)})" + clean[m_box.end():],
            "TypeError: box() missing 1 required positional argument: 'h'",
        ))

    if not candidates:
        return None
    broken, err = rng.choice(candidates)
    if broken == clean:
        return None

    user_msg = m3d.format_user_spec(rec["id"], rec["description"], dims_mm=rec["dims_mm"], joints=rec["joints"], tri_budget=rec["tri_budget"])
    repair_msg = (
        f"Compiler / validator rejected that program with:\n{err}\n\n"
        f"Fix every issue above (combine parts directly in `return s3d.assembly('{rec['id']}', *parts)` "
        f"instead of `s3d.join`; base seated at z=0; valid sand3d 1.7.0 material presets; unique primitive names) "
        f"and output the full corrected Python file."
    )
    return {
        "messages": [
            {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
            {"role": "user", "content": user_msg},
            {"role": "assistant", "content": f"```python\n{broken.rstrip()}\n```"},
            {"role": "user", "content": repair_msg},
            {"role": "assistant", "content": f"```python\n{clean.rstrip()}\n```"},
        ]
    }


def build_stage2_cubicwave(max_chars: int = 12000) -> tuple[list[dict], list[dict], list[dict], dict]:
    rng = random.Random(SEED)
    raw = m3d.collect_local_corpus(max_chars=max_chars)
    records = []
    for r in raw:
        if m3d.is_thin_wrapper(r["code"]):
            continue
        code = strip_main(r["code"])
        if "def build(" not in code or not is_valid_python(code):
            continue
        records.append({**r, "code": code})

    briefs = m3d.collect_work_order_briefs({r["id"] for r in records})

    # Split strictly by piece_id; hold out 1 timber cabin in valid so we measure real generalization
    uniq = sorted({r["id"] for r in records})
    rng.shuffle(uniq)
    held_valid = {"c12_log_cabin_porch_3x3"} & set(uniq)
    rest = [u for u in uniq if u not in held_valid]
    n_val = max(16, int(len(rest) * 0.06))
    n_test = max(12, int(len(rest) * 0.04))
    val_ids = set(rest[:n_val]) | held_valid
    test_ids = set(rest[n_val : n_val + n_test])
    train_ids = set(rest[n_val + n_test :])

    train_rows, valid_rows, test_rows = [], [], []
    repair_count = 0

    for r in records:
        pid = r["id"]
        target = valid_rows if pid in val_ids else (test_rows if pid in test_ids else train_rows)

        # 1. Canonical docstring + dims row
        u1 = m3d.format_user_spec(pid, r["description"], dims_mm=r["dims_mm"], joints=r["joints"], tri_budget=r["tri_budget"])
        target.append({
            "messages": [
                {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                {"role": "user", "content": u1},
                {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
            ]
        })

        # 2. Terse ID-only row (teaches C12 defaults without hand-fed mm)
        u2 = m3d.format_user_spec(pid, pid.replace("_", " "))
        target.append({
            "messages": [
                {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                {"role": "user", "content": u2},
                {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
            ]
        })

        # 3. Work-order brief rows (up to 2)
        for brief in briefs.get(pid, [])[:2]:
            u3 = m3d.format_user_spec(pid, f"Work order:\n{brief}\n\nBuild the piece `{pid}`.")
            target.append({
                "messages": [
                    {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                    {"role": "user", "content": u3},
                    {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
                ]
            })

        # 4. Synthetic multi-turn repair row (train split only, ~50% of pieces)
        if pid in train_ids and rng.random() < 0.55:
            rep = make_repair_row(r, rng)
            if rep is not None:
                train_rows.append(rep)
                repair_count += 1

    rng.shuffle(train_rows)
    stats = {
        "unique_programs": len(records),
        "train_programs": len(train_ids),
        "valid_programs": len(val_ids),
        "test_programs": len(test_ids),
        "stage2_train_rows": len(train_rows),
        "stage2_valid_rows": len(valid_rows),
        "stage2_test_rows": len(test_rows),
        "repair_rows": repair_count,
    }
    return train_rows, valid_rows, test_rows, stats


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    s1 = build_stage1_sandflow()
    random.Random(SEED).shuffle(s1)
    s2_tr, s2_va, s2_te, stats = build_stage2_cubicwave()

    files = {
        "stage1_train.jsonl": s1,
        "stage2_train.jsonl": s2_tr,
        "stage2_valid.jsonl": s2_va,
        "stage2_test.jsonl": s2_te,
    }
    for fname, rows in files.items():
        (OUT_DIR / fname).write_text("\n".join(json.dumps(x) for x in rows) + "\n")

    receipt = {"stage1_sandflow_rows": len(s1), **stats, "out_dir": str(OUT_DIR)}
    (OUT_DIR / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2), flush=True)

    api = HfApi()
    api.create_repo(HF_REPO, repo_type="dataset", private=True, exist_ok=True)
    api.upload_folder(
        repo_id=HF_REPO,
        repo_type="dataset",
        folder_path=str(OUT_DIR),
        path_in_repo="data",
        commit_message=f"v4 clean 2-stage: {len(s1)} Sandflow + {len(s2_tr)} CubicWave/repair",
    )
    print("UPLOADED", HF_REPO, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
