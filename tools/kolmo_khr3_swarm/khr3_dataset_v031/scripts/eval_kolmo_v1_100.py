#!/usr/bin/env python3
"""
Prompt 5 Acceptance Evaluator:
Samples 100 prompts (stratified, deterministic seed) from `data_kolmo_v1/valid.jsonl`,
generates completions through `llama-server.exe` serving the exported `Q4_K_M.gguf`
(or an already-running server via `--server`), compiles EVERY output via Node
`@khr3/cad@0.31.0` (`src/verify.mjs --stdin`), and writes the exact measured receipt
next to `data_kolmo_v1/manifest.json`.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import random
import subprocess
import time
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any


def wait_health(base_url: str, timeout_s: float = 90.0) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"{base_url.rstrip('/')}/health", timeout=2.5) as r:
                body = json.loads(r.read().decode("utf-8"))
                if body.get("status") == "ok":
                    return
        except Exception:
            pass
        time.sleep(0.4)
    raise RuntimeError(f"llama-server did not become healthy at {base_url} within {timeout_s}s")


def query_completion(base_url: str, messages: list[dict[str, str]], max_tokens: int) -> str:
    payload = json.dumps(
        {
            "messages": messages,
            "temperature": 0.0,
            "max_tokens": max_tokens,
        },
        ensure_ascii=False,
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/v1/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return (body["choices"][0]["message"]["content"] or "").strip()


def stratified_sample(rows: list[dict[str, Any]], n: int, seed: int) -> list[dict[str, Any]]:
    rng = random.Random(seed)
    by_fmt: dict[str, list[dict[str, Any]]] = {}
    for r in rows:
        fmt = r.get("completionFormat", "unknown")
        by_fmt.setdefault(fmt, []).append(r)
    for grp in by_fmt.values():
        rng.shuffle(grp)
    selected: list[dict[str, Any]] = []
    # Proportional allocation across completion formats
    total = len(rows)
    for fmt, grp in sorted(by_fmt.items()):
        take = max(1, round(n * len(grp) / total))
        selected.extend(grp[:take])
    # Adjust to exact n
    used = {id(r) for r in selected}
    leftovers = [r for r in rows if id(r) not in used]
    rng.shuffle(leftovers)
    while len(selected) < n and leftovers:
        selected.append(leftovers.pop())
    if len(selected) > n:
        rng.shuffle(selected)
        selected = selected[:n]
    return selected


def verify_batch(dataset_root: Path, rows: list[dict[str, Any]], outputs: list[str]) -> list[dict[str, Any]]:
    payload_lines = []
    for row, code in zip(rows, outputs):
        opts: dict[str, Any] = {
            "allowMultiIsland": True,
            "skipZFightCheck": True,
            "allowDuplicateTriangles": True,
            "maxTriangles": 80000,
        }
        if row.get("boundsMm"):
            opts["expectedBoundsMm"] = row["boundsMm"]
            opts["boundsToleranceRatio"] = 0.15
        if row.get("minYMm") is not None:
            opts["expectedMinYMm"] = row["minYMm"]
            opts["minYToleranceMm"] = 2.5
        else:
            opts["expectedMinYMm"] = 0
            opts["minYToleranceMm"] = 2.5
        payload_lines.append(json.dumps({"code": code, "options": opts}, ensure_ascii=False))

    proc = subprocess.run(
        ["node", str(dataset_root / "src" / "verify.mjs"), "--stdin"],
        cwd=str(dataset_root),
        input="\n".join(payload_lines),
        text=True,
        capture_output=True,
        timeout=300,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"verify.mjs failed (rc={proc.returncode}): {proc.stderr[:1000]}")
    reports: list[dict[str, Any]] = []
    for line in proc.stdout.strip().splitlines():
        reports.append(json.loads(line))
    return reports


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-root", default=r"D:\khr3-dataset")
    ap.add_argument("--gguf", required=True)
    ap.add_argument("--server-exe", default=r"D:\AI\llama-b13054-cuda12.4\llama-server.exe")
    ap.add_argument("--port", type=int, default=8091)
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--max-tokens", type=int, default=2048)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    root = Path(args.dataset_root)
    valid_path = root / "data_kolmo_v1" / "valid.jsonl"
    valid_rows = [json.loads(l) for l in valid_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    sample = stratified_sample(valid_rows, min(args.n, len(valid_rows)), args.seed)
    out_path = Path(args.out) if args.out else (root / "data_kolmo_v1" / "eval_100_receipt.json")

    llama_proc = subprocess.Popen(
        [
            args.server_exe,
            "-m",
            args.gguf,
            "--host",
            "127.0.0.1",
            "--port",
            str(args.port),
            "-ngl",
            "99",
            "-np",
            str(args.workers),
            "-cb",
            "-c",
            "16384",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    base_url = f"http://127.0.0.1:{args.port}"
    t0 = time.perf_counter()
    try:
        wait_health(base_url, timeout_s=90.0)
        outputs: list[str] = [""] * len(sample)

        def _gen(idx_row: tuple[int, dict[str, Any]]) -> tuple[int, str]:
            idx, r = idx_row
            try:
                return idx, query_completion(base_url, r["messages"][:2], args.max_tokens)
            except Exception as e:
                return idx, f"// GENERATION_ERROR: {e}"

        done = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for idx, text in pool.map(_gen, enumerate(sample)):
                outputs[idx] = text
                done += 1
                if done % 10 == 0 or done == len(sample):
                    print(f"[eval-100] generated {done}/{len(sample)} ({time.perf_counter() - t0:.1f}s)", flush=True)
    finally:
        llama_proc.terminate()
        try:
            llama_proc.wait(timeout=10)
        except Exception:
            llama_proc.kill()

    reports = verify_batch(root, sample, outputs)
    compiled_ok = 0
    zero_trimesh_and_min_y0 = 0
    strict_ok = 0
    by_fmt: dict[str, dict[str, int]] = {}
    issue_counts: Counter[str] = Counter()
    row_details: list[dict[str, Any]] = []

    for row, rep, code in zip(sample, reports, outputs):
        fmt = row.get("completionFormat", "unknown")
        bucket = by_fmt.setdefault(fmt, {"total": 0, "compiled": 0, "zero_trimesh_minY0": 0, "strict_ok": 0})
        bucket["total"] += 1

        metrics = rep.get("metrics") or {}
        issues = rep.get("issues") or []
        did_compile = bool(metrics) and not any("Syntax" in str(x) or "parse" in str(x).lower() or "compile" in str(x).lower() for x in issues)
        # More accurate: check if glbBytes > 0 (meaning @khr3/cad@0.31.0 compiled & exported a GLB!)
        did_compile = int(metrics.get("glbBytes") or 0) > 0
        trimesh_count = int(metrics.get("trimeshCount") or metrics.get("trimeshColliders") or 0)
        min_y_mm = metrics.get("minYMm")
        expected_min_y = row.get("minYMm", 0)
        min_y_ok = (min_y_mm is not None) and (abs(float(min_y_mm) - float(expected_min_y)) <= 2.5)
        is_min_y0 = (min_y_mm is not None) and (abs(float(min_y_mm)) <= 2.5)
        is_clean = did_compile and trimesh_count == 0 and (is_min_y0 or min_y_ok)
        is_strict = bool(rep.get("ok"))

        if did_compile:
            compiled_ok += 1
            bucket["compiled"] += 1
        if is_clean:
            zero_trimesh_and_min_y0 += 1
            bucket["zero_trimesh_minY0"] += 1
        if is_strict:
            strict_ok += 1
            bucket["strict_ok"] += 1
        for iss in issues:
            issue_counts[str(iss).split(":")[0][:60]] += 1

        row_details.append(
            {
                "id": row.get("id"),
                "completionFormat": fmt,
                "domain": row.get("domain"),
                "compiled": did_compile,
                "trimeshCount": trimesh_count,
                "minYMm": min_y_mm,
                "expectedMinYMm": expected_min_y,
                "zeroTrimeshAndMinY0": is_clean,
                "strictOk": is_strict,
                "reward": rep.get("reward", 0.0),
                "glbBytes": metrics.get("glbBytes", 0),
                "issues": issues[:5],
                "outputChars": len(code),
            }
        )

    n = len(sample)
    receipt = {
        "model_gguf": str(args.gguf),
        "valid_split": str(valid_path),
        "sample_n": n,
        "seed": args.seed,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "compiled_glb_count": compiled_ok,
        "compiled_glb_rate": round(compiled_ok / n, 4),
        "zero_trimesh_and_minY0_count": zero_trimesh_and_min_y0,
        "zero_trimesh_and_minY0_rate": round(zero_trimesh_and_min_y0 / n, 4),
        "strict_verifier_ok_count": strict_ok,
        "strict_verifier_ok_rate": round(strict_ok / n, 4),
        "by_format": by_fmt,
        "top_issues": issue_counts.most_common(15),
        "rows": row_details,
    }
    out_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {k: v for k, v in receipt.items() if k != "rows"},
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
