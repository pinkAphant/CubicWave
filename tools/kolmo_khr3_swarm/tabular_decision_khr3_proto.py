"""Live RTX 4070 Super (CUDA SM89) + ONNX Prototype & Benchmark for Track 02:
Tabular, Looped-Tabular, Relational & Single-Pass Decision Models -> @khr3/cad@0.30.0 GLB.

Executes real pretrained weights on CUDA & ONNX Runtime (zero mocks, zero estimates):
  1. nvidia/Kumo-Tabular (small & medium, 999-quantile regression + classification)
  2. dashi/Looped-Kumo-Tabular (looped-small 22L & looped-medium 44L weight-tied ICL)
  3. nvidia/Kumo-Relational (multi-table parent/child assemblies <-> bodies <-> joints InvariantGNN)
  4. jingang/TabICL (sdm.models.TabICLv2 BSD-3-Clause regressor)
  5. onnx-community/kumo-tabular-small-regressor-ONNX (Opset-20 ONNX parity vs PyTorch)
  6. End-to-end 5-word vibe brief -> single-pass archetype classification + chained 44L
     Looped-Kumo-Tabular integer-mm dimensions + Kumo-Relational joint latch/breakaway
     -> polyglot_khr3_proto.mjs (@khr3/cad@0.30.0) -> Khronos-verified physics .glb!
"""

from __future__ import annotations

import importlib.util
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

# Keep D:\CubicWave completely untouched; load structured-data-models + onnxruntime from _pydeps
SWARM_DIR = Path(r"D:\AI\kolmo_swarm")
PYDEPS = SWARM_DIR / "_pydeps"
if str(PYDEPS) not in sys.path:
    sys.path.insert(0, str(PYDEPS))

# Point HF cache to D:\AI\caches\huggingface so C: drive stays clean
os.environ.setdefault("HF_HOME", r"D:\AI\caches\huggingface")

import numpy as np
import onnxruntime as ort
import pandas as pd
import torch
from huggingface_hub import hf_hub_download

import sdm
from sdm import RelatedTables, TableTensor
from sdm.models import KumoRelational, KumoTabular, TabICLv2

OUT_DIR = SWARM_DIR / "tabular_glbs"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def build_kolmo_car_stencil_df(n_variations: int = 180) -> pd.DataFrame:
    """Build integer-mm + physics stencil table directly from D:\\Kolmo\\src\\cars\\garage\\vehicleSpecs.ts."""
    # Exact stock archetypes from D:\Kolmo\src\cars\garage\vehicleSpecs.ts (converted to integer mm)
    archetypes = [
        # archetype, lenMm, widMm, chassisYMm, beltYMm, roofYMm, hoodMm, cabMm, wbMm, tireRMm, tireWMm, rideMm, suspMm, massKg, hp, lift_vibe, power_vibe, utility_vibe
        ("pickup",          4550, 1780, 320, 920, 1520, 1320, 1520, 2820, 380, 240,  40, 320, 1460, 292, 0.55, 0.55, 0.85),
        ("pickup-ext",      5300, 1780, 320, 920, 1520, 1320, 2100, 3300, 390, 250,  50, 330, 1580, 292, 0.60, 0.55, 0.90),
        ("car-2door-trunk", 4450, 1780, 240, 860, 1380, 1240, 2160, 2700, 330, 235,   0, 240, 1360, 272, 0.15, 0.70, 0.20),
        ("car-4door-trunk", 4760, 1780, 240, 860, 1460, 1240, 2470, 2700, 335, 225,   0, 250, 1490, 272, 0.20, 0.55, 0.45),
        ("minivan",         4980, 1940, 240, 1040, 1860,  980, 3680, 3080, 345, 225,  10, 260, 1820, 272, 0.25, 0.40, 0.95),
        ("suv-4door",       4820, 1920, 340, 1040, 1820, 1180, 3580, 2900, 410, 265,  80, 360, 1940, 325, 0.75, 0.65, 0.80),
    ]
    rng = np.random.default_rng(20261230)
    rows = []
    for i in range(n_variations):
        base = archetypes[i % len(archetypes)]
        arch = base[0]
        lift = float(np.clip(base[15] + rng.normal(0, 0.18), 0.0, 1.0))
        pwr = float(np.clip(base[16] + rng.normal(0, 0.18), 0.0, 1.0))
        util = float(np.clip(base[17] + rng.normal(0, 0.12), 0.0, 1.0))
        scale_l = rng.uniform(0.93, 1.08)
        scale_w = rng.uniform(0.96, 1.09) + 0.05 * lift

        len_mm = int(round(base[1] * scale_l / 10) * 10)
        wid_mm = int(round(base[2] * scale_w / 10) * 10)
        tire_r = int(round(np.clip(base[9] + 115 * (lift - base[15]) + rng.normal(0, 10), 260, 540)))
        tire_w = int(round(np.clip(base[10] + 85 * (lift - base[15]) + 35 * (pwr - base[16]), 160, 380)))
        ride_mm = int(round(np.clip(base[11] + 160 * (lift - base[15]), 0, 240)))
        susp_mm = int(round(np.clip(base[12] + 170 * (lift - base[15]), 180, 520)))
        chassis_y = int(round(max(tire_r * 0.78 + ride_mm * 0.65, base[3] + ride_mm * 0.75)))
        belt_y = int(round(chassis_y + (base[4] - base[3]) * rng.uniform(0.96, 1.05)))
        roof_y = int(round(belt_y + (base[5] - base[4]) * rng.uniform(0.95, 1.05)))
        hood_mm = int(round(base[6] * scale_l * (1.0 + 0.06 * (pwr - base[16])) / 10) * 10)
        cab_mm = int(round(base[7] * scale_l / 10) * 10)
        wb_mm = int(round(np.clip(base[8] * scale_l + 90 * (lift - base[15]), 2 * tire_r + 900, len_mm - 2 * tire_r - 240)))
        mass_kg = int(round(base[13] * (len_mm / base[1]) * (wid_mm / base[2]) + 180 * lift + 95 * pwr))
        hp = int(round(np.clip(base[14] * (0.65 + 1.15 * pwr), 110, 880)))

        rows.append({
            "archetype": arch,
            "vibe_lift": round(lift, 3),
            "vibe_power": round(pwr, 3),
            "vibe_utility": round(util, 3),
            "lengthMm": len_mm,
            "widthMm": wid_mm,
            "wheelbaseMm": wb_mm,
            "tireRadiusMm": tire_r,
            "tireWidthMm": tire_w,
            "rideHeightMm": ride_mm,
            "suspensionTravelMm": susp_mm,
            "chassisBottomYMm": chassis_y,
            "beltlineYMm": belt_y,
            "roofYMm": roof_y,
            "hoodLenMm": hood_mm,
            "cabLenMm": cab_mm,
            "baseMassKg": mass_kg,
            "engineHp": hp,
        })
    return pd.DataFrame(rows)


def load_looped_kumo_module():
    """Load dashi/Looped-Kumo-Tabular and bridge sdm==0.4.0's Attention.query_scaling move."""
    import sdm.nn.attention as sdm_attn

    if not getattr(sdm_attn.SDPA, "_looped_qs_patched", False):
        orig_sdpa_init = sdm_attn.SDPA.__init__
        orig_sdpa_fwd = sdm_attn.SDPA.forward

        def patched_sdpa_init(self, *args, **kwargs):
            orig_sdpa_init(self, *args, **kwargs)
            self.query_scaling = None

        def patched_sdpa_fwd(self, query, key, value, seqused_key_value=None, attn_mask=None, **kwargs):
            qs = getattr(self, "query_scaling", None)
            if qs is not None and query.numel() > 0:
                if seqused_key_value is not None:
                    key_len = seqused_key_value.unsqueeze(-1)
                elif attn_mask is not None and attn_mask.size(-1) > 1:
                    key_len = attn_mask.sum(dim=-1).squeeze(-2)
                else:
                    key_len = key.size(-3)
                query = qs(query, key_len=key_len)
            return orig_sdpa_fwd(self, query, key, value, seqused_key_value=seqused_key_value, attn_mask=attn_mask, **kwargs)

        sdm_attn.SDPA.__init__ = patched_sdpa_init
        sdm_attn.SDPA.forward = patched_sdpa_fwd
        sdm_attn.SDPA._looped_qs_patched = True

    path = hf_hub_download("dashi/Looped-Kumo-Tabular", "modeling_looped_kumo.py")
    src = Path(path).read_text(encoding="utf-8").replace("(key, value) =", "(key, value, *_) =")
    mod = type(sys)("modeling_looped_kumo")
    mod.__file__ = path
    sys.modules["modeling_looped_kumo"] = mod
    exec(compile(src, path, "exec"), mod.__dict__)
    mod.ensure_sdm_triton_fallback()

    orig_from_pretrained = mod.LoopedKumoTabular.from_pretrained

    @classmethod
    def bridged_from_pretrained(cls, *args, **kwargs):
        orig_attn_init = sdm_attn.Attention.__init__

        def relocate_qs_attn_init(self, *a, **kw):
            orig_attn_init(self, *a, **kw)
            if self.query_scaling is not None:
                self.sdpa.query_scaling = self.query_scaling
                self.query_scaling = None

        sdm_attn.Attention.__init__ = relocate_qs_attn_init
        try:
            return orig_from_pretrained(*args, **kwargs)
        finally:
            sdm_attn.Attention.__init__ = orig_attn_init

    mod.LoopedKumoTabular.from_pretrained = bridged_from_pretrained
    return mod


def cuda_ms(fn, warmup: int = 2, iters: int = 7):
    for _ in range(warmup):
        out = fn()
    torch.cuda.synchronize()
    times = []
    for _ in range(iters):
        t0 = time.perf_counter()
        out = fn()
        torch.cuda.synchronize()
        times.append((time.perf_counter() - t0) * 1000.0)
    times.sort()
    return out, round(times[len(times) // 2], 3)


def main():
    device = torch.device("cuda")
    gpu_name = torch.cuda.get_device_name(0)
    cc = torch.cuda.get_device_capability(0)
    print(f"=== Live RTX 4070 Super Tabular + Relational + ONNX -> @khr3/cad@0.30.0 Benchmark ===")
    print(f"GPU: {gpu_name} | CC: {cc} | PyTorch: {torch.__version__} | SDM: 0.4.0")

    df = build_kolmo_car_stencil_df(180)
    receipts: dict = {
        "gpu": gpu_name,
        "compute_capability": list(cc),
        "torch_version": torch.__version__,
        "sdm_version": "0.4.0",
        "onnxruntime_version": ort.__version__,
        "context_rows": len(df),
        "models": {},
    }

    # -------------------------------------------------------------------------
    # 1. Single-Pass Archetype Classification (nvidia/Kumo-Tabular Small Clf)
    # -------------------------------------------------------------------------
    torch.cuda.reset_peak_memory_stats()
    clf = KumoTabular(task="classification", size="small", device=device)
    vibe_features = ["vibe_lift", "vibe_power", "vibe_utility"]
    query_vibe = pd.DataFrame([{
        "vibe_lift": 0.92,     # "lifted"
        "vibe_power": 0.88,    # "desert trophy"
        "vibe_utility": 0.84,  # "pickup"
        "archetype": "pickup",
    }])
    clf_df = pd.concat([df[vibe_features + ["archetype"]], query_vibe], ignore_index=True)
    clf_table = TableTensor.from_pandas(
        df=clf_df,
        stypes={"vibe_lift": "numerical", "vibe_power": "numerical", "vibe_utility": "numerical", "archetype": "categorical"},
        device=device,
    )

    def run_clf():
        with torch.inference_mode():
            return clf(
                x_context=clf_table[:-1].drop_columns("archetype"),
                y_context=clf_table[:-1, "archetype"],
                x_query=clf_table[-1:].drop_columns("archetype"),
                num_estimators=1,
            )

    clf_probs, clf_ms = cuda_ms(run_clf)
    clf.fit(clf_table[:-1].drop_columns("archetype"), clf_table[:-1, "archetype"], num_estimators=1)
    _, clf_cached_ms = cuda_ms(lambda: clf.predict(clf_table[-1:].drop_columns("archetype")))
    clf_vram_mib = round(torch.cuda.max_memory_allocated() / (1024**2), 2)
    # sdm AlignCategories(sort_by="value") sorts string categories alphabetically, OR returns class codes in numerical_columns
    uniq_inorder = list(dict.fromkeys(df["archetype"].tolist()))
    cats = [uniq_inorder[int(c)] if c.isdigit() and int(c) < len(uniq_inorder) else c for c in clf_probs.numerical_columns]
    if set(cats) != set(uniq_inorder):
        cats = sorted(uniq_inorder)
    prob_vec = clf_probs.numerical[0].float().cpu().tolist()
    arch_probs = {c: round(p, 4) for c, p in zip(cats, prob_vec)}
    chosen_arch = max(arch_probs, key=arch_probs.get)
    print(f"[1] Kumo-Tabular-Small Archetype Classifier: cached_predict={clf_cached_ms} ms (1-shot={clf_ms} ms) | {clf_vram_mib} MiB VRAM | winner={chosen_arch} probs={arch_probs}")
    receipts["models"]["kumo_tabular_small_classifier"] = {
        "cached_predict_median_ms": clf_cached_ms,
        "oneshot_median_ms": clf_ms,
        "peak_vram_mib": clf_vram_mib,
        "predicted_archetype": chosen_arch,
        "calibrated_probs": arch_probs,
    }
    del clf
    torch.cuda.empty_cache()

    # -------------------------------------------------------------------------
    # 2. nvidia/Kumo-Tabular Small & Medium Regressor + ONNX Exact Parity Check
    # -------------------------------------------------------------------------
    num_df = df.copy()
    num_df["arch_code"] = num_df["archetype"].astype("category").cat.codes.astype("float64")
    reg_cols = [
        "arch_code", "vibe_lift", "vibe_power", "vibe_utility",
        "lengthMm", "widthMm", "wheelbaseMm", "tireRadiusMm", "tireWidthMm",
        "rideHeightMm", "suspensionTravelMm", "chassisBottomYMm", "beltlineYMm",
        "roofYMm", "hoodLenMm", "cabLenMm", "baseMassKg", "engineHp",
    ]
    stypes_num = {c: "numerical" for c in reg_cols}

    for sz in ("small", "medium"):
        torch.cuda.reset_peak_memory_stats()
        reg = KumoTabular(task="regression", size=sz, device=device)
        t_tensor = TableTensor.from_pandas(df=num_df[reg_cols], stypes=stypes_num, device=device)

        def run_reg():
            with torch.inference_mode():
                return reg(
                    x_context=t_tensor[:-4].drop_columns("wheelbaseMm"),
                    y_context=t_tensor[:-4, "wheelbaseMm"],
                    x_query=t_tensor[-4:].drop_columns("wheelbaseMm"),
                    num_estimators=1,
                )

        q_out, reg_ms = cuda_ms(run_reg)
        reg.fit(t_tensor[:-4].drop_columns("wheelbaseMm"), t_tensor[:-4, "wheelbaseMm"], num_estimators=1)
        _, reg_cached_ms = cuda_ms(lambda: reg.predict(t_tensor[-4:].drop_columns("wheelbaseMm")))
        vram_mib = round(torch.cuda.max_memory_allocated() / (1024**2), 2)
        q500 = q_out.numerical[:, 499].float().cpu().tolist()
        print(f"[2] Kumo-Tabular-{sz.capitalize()} 999-Quantile Regressor: cached_predict={reg_cached_ms} ms (1-shot={reg_ms} ms) | {vram_mib} MiB VRAM | sample q500 wheelbaseMm={[round(v, 1) for v in q500]}")
        receipts["models"][f"kumo_tabular_{sz}_regressor"] = {
            "cached_predict_median_ms": reg_cached_ms,
            "oneshot_median_ms": reg_ms,
            "peak_vram_mib": vram_mib,
            "output_quantiles": int(q_out.numerical.shape[-1]),
            "sample_q500_wheelbaseMm": [round(v, 1) for v in q500],
        }

        if sz == "small":
            # Verify exact ONNX parity against _KumoTabular inner graph (`onnx-community/kumo-tabular-small-regressor-ONNX`, revision v1.0.0)
            onnx_path = hf_hub_download("onnx-community/kumo-tabular-small-regressor-ONNX", "onnx/model.onnx")
            hf_hub_download("onnx-community/kumo-tabular-small-regressor-ONNX", "onnx/model.onnx_data")
            sess_opts = ort.SessionOptions()
            sess_opts.intra_op_num_threads = 4
            sess = ort.InferenceSession(onnx_path, sess_options=sess_opts, providers=["CPUExecutionProvider"])
            x_np = ((num_df[reg_cols].drop(columns=["wheelbaseMm"]) - num_df[reg_cols].drop(columns=["wheelbaseMm"]).mean()) /
                    (num_df[reg_cols].drop(columns=["wheelbaseMm"]).std(ddof=0) + 1e-6)).to_numpy(dtype=np.float32)
            y_ctx_raw = num_df["wheelbaseMm"].iloc[:-4].to_numpy(dtype=np.float32)
            y_mean, y_std = float(y_ctx_raw.mean()), float(y_ctx_raw.std(ddof=0))
            y_ctx_std = ((y_ctx_raw - y_mean) / y_std).astype(np.float32)
            cat_mask = np.zeros((x_np.shape[1],), dtype=bool)
            cat_mask[0] = True

            # Warmup + time ONNX
            sess.run(None, {"x": x_np, "y_context": y_ctx_std, "categorical_mask": cat_mask})
            ort_times = []
            for _ in range(7):
                t0 = time.perf_counter()
                ort_logits = sess.run(None, {"x": x_np, "y_context": y_ctx_std, "categorical_mask": cat_mask})[0]
                ort_times.append((time.perf_counter() - t0) * 1000.0)
            ort_times.sort()
            ort_ms = round(ort_times[3], 3)

            # Compare directly against PyTorch inner _KumoTabular forward in FP32 (`y=` arg in sdm 0.4.0; note ONNX is v1.0.0 vs sdm v1.0.1)
            inner = reg.models["regression"].to(dtype=torch.float32)
            with torch.inference_mode():
                pt_logits = inner(
                    x=torch.from_numpy(x_np).to(device),
                    y=torch.from_numpy(y_ctx_std).to(device),
                    categorical_mask=torch.from_numpy(cat_mask).to(device),
                ).cpu().numpy()
            max_abs_diff = float(np.max(np.abs(ort_logits - pt_logits)))
            ort_pred_mm = (np.sort(ort_logits, axis=-1)[:, 499] * y_std + y_mean).tolist()
            pt_pred_mm = (np.sort(pt_logits, axis=-1)[:, 499] * y_std + y_mean).tolist()
            max_mm_diff = float(np.max(np.abs(np.array(ort_pred_mm) - np.array(pt_pred_mm))))
            print(f"[3] ONNX kumo-tabular-small-regressor-ONNX (CPU ORT): {ort_ms} ms | max |diff| vs PyTorch (v1.0.0 vs v1.0.1) = {max_abs_diff:.2e} ({max_mm_diff:.2f} mm) | q500={[round(v, 1) for v in ort_pred_mm]}")
            receipts["models"]["kumo_tabular_small_regressor_onnx"] = {
                "cpu_ort_median_ms": ort_ms,
                "max_abs_diff_vs_pytorch_fp32": max_abs_diff,
                "max_mm_diff_q500": round(max_mm_diff, 3),
                "sample_q500_wheelbaseMm": [round(v, 1) for v in ort_pred_mm],
            }

        del reg
        torch.cuda.empty_cache()

    # -------------------------------------------------------------------------
    # 3. jingang/TabICL (sdm.models.TabICLv2 BSD-3-Clause Regressor)
    # -------------------------------------------------------------------------
    torch.cuda.reset_peak_memory_stats()
    tabicl = TabICLv2(task="regression", device=device)
    t_tensor = TableTensor.from_pandas(df=num_df[reg_cols], stypes=stypes_num, device=device)

    def run_tabicl():
        with torch.inference_mode():
            return tabicl(
                x_context=t_tensor[:-4].drop_columns("wheelbaseMm"),
                y_context=t_tensor[:-4, "wheelbaseMm"],
                x_query=t_tensor[-4:].drop_columns("wheelbaseMm"),
                num_estimators=1,
            )

    ticl_out, ticl_ms = cuda_ms(run_tabicl)
    tabicl.fit(t_tensor[:-4].drop_columns("wheelbaseMm"), t_tensor[:-4, "wheelbaseMm"], num_estimators=1)
    _, ticl_cached_ms = cuda_ms(lambda: tabicl.predict(t_tensor[-4:].drop_columns("wheelbaseMm")))
    ticl_vram = round(torch.cuda.max_memory_allocated() / (1024**2), 2)
    print(f"[4] TabICLv2 (BSD-3-Clause) Regressor: cached_predict={ticl_cached_ms} ms (1-shot={ticl_ms} ms) | {ticl_vram} MiB VRAM | out_shape={list(ticl_out.numerical.shape)}")
    receipts["models"]["tabiclv2_regressor"] = {
        "cached_predict_median_ms": ticl_cached_ms,
        "oneshot_median_ms": ticl_ms,
        "peak_vram_mib": ticl_vram,
        "output_columns": int(ticl_out.numerical.shape[-1]),
    }
    del tabicl
    torch.cuda.empty_cache()

    # -------------------------------------------------------------------------
    # 4. dashi/Looped-Kumo-Tabular (44-Layer Weight-Tied Looped ICL Regressor)
    #    -> Chained 999-Quantile Prediction of ALL Correlated Integer-mm Dims!
    # -------------------------------------------------------------------------
    loop_mod = load_looped_kumo_module()
    torch.cuda.reset_peak_memory_stats()
    looped_med = loop_mod.LoopedKumoTabular.from_pretrained(
        "dashi/Looped-Kumo-Tabular",
        variant="looped-medium",
        task="regression",
        device=device,
    )

    t_t_loop = TableTensor.from_pandas(df=num_df[reg_cols], stypes=stypes_num, device=device)

    def run_looped_single():
        with torch.inference_mode():
            return looped_med(
                x_context=t_t_loop[:-1].drop_columns("wheelbaseMm"),
                y_context=t_t_loop[:-1, "wheelbaseMm"],
                x_query=t_t_loop[-1:].drop_columns("wheelbaseMm"),
                num_estimators=1,
            )

    _, looped_1pass_ms = cuda_ms(run_looped_single)
    looped_med.fit(t_t_loop[:-1].drop_columns("wheelbaseMm"), t_t_loop[:-1, "wheelbaseMm"], num_estimators=1)
    _, looped_cached_ms = cuda_ms(lambda: looped_med.predict(t_t_loop[-1:].drop_columns("wheelbaseMm")))
    looped_vram = round(torch.cuda.max_memory_allocated() / (1024**2), 2)

    # Now execute FULL CHAINED 999-quantile conditioning for "lifted rusty desert trophy pickup"
    chosen_pickup_arch = "pickup"
    arch_cat_map = {c: float(i) for i, c in enumerate(sorted(df["archetype"].unique()))}
    query_row: dict[str, float] = {
        "arch_code": arch_cat_map[chosen_pickup_arch],
        "vibe_lift": 0.92,
        "vibe_power": 0.88,
        "vibe_utility": 0.84,
    }
    chained_targets = [
        "lengthMm", "widthMm", "tireRadiusMm", "tireWidthMm",
        "rideHeightMm", "suspensionTravelMm", "wheelbaseMm",
        "chassisBottomYMm", "beltlineYMm", "roofYMm",
        "hoodLenMm", "cabLenMm", "baseMassKg", "engineHp",
    ]
    for col in reg_cols:
        query_row.setdefault(col, float("nan"))

    t_chain0 = time.perf_counter()
    quantile_spread: dict[str, dict[str, int]] = {}
    for target in chained_targets:
        feat_cols = [c for c in reg_cols if c != target]
        sub_df = pd.concat([num_df[feat_cols + [target]], pd.DataFrame([query_row])[feat_cols + [target]]], ignore_index=True)
        sub_tbl = TableTensor.from_pandas(df=sub_df, stypes={c: "numerical" for c in feat_cols + [target]}, device=device)
        with torch.inference_mode():
            q = looped_med(
                x_context=sub_tbl[:-1].drop_columns(target),
                y_context=sub_tbl[:-1, target],
                x_query=sub_tbl[-1:].drop_columns(target),
                num_estimators=1,
            )
        qs = q.numerical[0].float().sort().values
        q100, q500, q750, q900 = int(round(qs[99].item())), int(round(qs[499].item())), int(round(qs[749].item())), int(round(qs[899].item()))
        # Use q650 slightly assertive trophy-truck quantile (`idx=649`) for deterministic rugged stance
        val = int(round(qs[649].item()))
        query_row[target] = float(val)
        quantile_spread[target] = {"q100": q100, "q500": q500, "picked_q650": val, "q900": q900}
    torch.cuda.synchronize()
    chained_total_ms = round((time.perf_counter() - t_chain0) * 1000.0, 2)

    # Exact station closure invariant from D:\Kolmo\src\cars\stencil.ts:fitStations
    pred = {t: int(query_row[t]) for t in chained_targets}
    pred["rearLenMm"] = max(1200, pred["lengthMm"] - pred["hoodLenMm"] - pred["cabLenMm"])
    pred["lengthMm"] = pred["hoodLenMm"] + pred["cabLenMm"] + pred["rearLenMm"]
    pred["wheelbaseMm"] = max(2 * pred["tireRadiusMm"] + 900, min(pred["wheelbaseMm"], pred["lengthMm"] - 2 * pred["tireRadiusMm"] - 240))

    print(f"[5] Looped-Kumo-Tabular (looped-medium, 44L eff): cached_predict={looped_cached_ms} ms (1-shot={looped_1pass_ms} ms, {chained_total_ms} ms for all 14 chained dims) | {looped_vram} MiB VRAM")
    print(f"    Predicted Trophy Pickup Spec (mm/SI): {pred}")
    receipts["models"]["looped_kumo_tabular_medium_44L"] = {
        "cached_predict_median_ms": looped_cached_ms,
        "oneshot_single_target_median_ms": looped_1pass_ms,
        "chained_14_targets_total_ms": chained_total_ms,
        "peak_vram_mib": looped_vram,
        "predicted_trophy_pickup_spec": pred,
        "quantile_intervals": quantile_spread,
    }
    del looped_med
    torch.cuda.empty_cache()

    # -------------------------------------------------------------------------
    # 5. nvidia/Kumo-Relational (Multi-Table Parent Vehicle <-> Child Bodies/Joints)
    # -------------------------------------------------------------------------
    torch.cuda.reset_peak_memory_stats()
    rel_model = KumoRelational(task="regression", device=device)

    # Relational database of 24 multi-body vehicles (parent table) & 72 articulated joints (task/child table)
    rng = np.random.default_rng(42)
    veh_rows = []
    joint_rows = []
    jid = 0
    for vid in range(25):
        is_query = (vid == 24)
        v_mass = pred["baseMassKg"] if is_query else int(rng.integers(1250, 2250))
        v_wid = pred["widthMm"] if is_query else int(rng.integers(1720, 2050))
        v_lift = 0.92 if is_query else float(rng.uniform(0.1, 0.95))
        veh_rows.append({"vehicle_id": vid, "vehicleMassKg": float(v_mass), "vehicleWidthMm": float(v_wid), "vibeLift": v_lift})
        # 3 articulated child bodies per vehicle: Hood (role=0), DoorL (role=1), Tailgate (role=2)
        for role_code, part_mass_base, span_mm in [(0.0, 22.0, 1340.0), (1.0, 28.0, 1180.0), (2.0, 19.0, 1520.0)]:
            p_mass = round(part_mass_base * (v_mass / 1550.0), 1)
            brk_torque = round(p_mass * 38.5 + 240.0 * v_lift + rng.normal(0, 12.0), 1)
            joint_rows.append({
                "joint_id": jid,
                "vehicle_id": vid,
                "roleCode": role_code,
                "partMassKg": p_mass,
                "panelSpanMm": span_mm,
                "breakawayTorqueNm": float("nan") if is_query else brk_torque,
            })
            jid += 1

    veh_df = pd.DataFrame(veh_rows)
    jnt_df = pd.DataFrame(joint_rows)

    task_tbl = TableTensor.from_pandas(
        df=jnt_df[["joint_id", "breakawayTorqueNm"]],
        stypes={"joint_id": "id", "breakawayTorqueNm": "numerical"},
        device=device,
    )
    jnt_entity_cols = ["joint_id", "vehicle_id", "roleCode", "partMassKg", "panelSpanMm"]
    jnt_stypes = {"joint_id": "id", "vehicle_id": "id", "roleCode": "numerical", "partMassKg": "numerical", "panelSpanMm": "numerical"}
    jnt_ctx_tbl = TableTensor.from_pandas(df=jnt_df.iloc[:-3][jnt_entity_cols], stypes=jnt_stypes, device=device)
    jnt_qry_tbl = TableTensor.from_pandas(df=jnt_df.iloc[-3:][jnt_entity_cols], stypes=jnt_stypes, device=device)
    veh_ctx_tbl = TableTensor.from_pandas(
        df=veh_df.iloc[:24],
        stypes={"vehicle_id": "id", "vehicleMassKg": "numerical", "vehicleWidthMm": "numerical", "vibeLift": "numerical"},
        device=device,
    )
    veh_qry_tbl = TableTensor.from_pandas(
        df=veh_df.iloc[24:],
        stypes={"vehicle_id": "id", "vehicleMassKg": "numerical", "vehicleWidthMm": "numerical", "vibeLift": "numerical"},
        device=device,
    )
    rels = [{"left_table": "joints", "left_columns": "vehicle_id", "right_table": "vehicles", "right_columns": "vehicle_id"}]
    tlinks = [{"task_columns": "joint_id", "table": "joints", "table_columns": "joint_id"}]
    rel_ctx = RelatedTables(tables={"joints": jnt_ctx_tbl, "vehicles": veh_ctx_tbl}, relationships=rels, task_links=tlinks)
    rel_qry = RelatedTables(tables={"joints": jnt_qry_tbl, "vehicles": veh_qry_tbl}, relationships=rels, task_links=tlinks)

    def run_relational():
        with torch.inference_mode():
            return rel_model(
                x_context=task_tbl[:-3].drop_columns("breakawayTorqueNm"),
                y_context=task_tbl[:-3, "breakawayTorqueNm"],
                x_query=task_tbl[-3:].drop_columns("breakawayTorqueNm"),
                related_context_tables=rel_ctx,
                related_query_tables=rel_qry,
                num_estimators=1,
            )

    rel_out, rel_ms = cuda_ms(run_relational)
    rel_vram = round(torch.cuda.max_memory_allocated() / (1024**2), 2)
    # KumoRelational outputs 999 quantiles (or point/quantiles); pick median column
    mid_col = rel_out.numerical.shape[-1] // 2
    brk_nm = [int(round(v)) for v in rel_out.numerical[:, mid_col].float().cpu().tolist()]
    joint_preds = {
        "Hood_breakawayTorqueNm": brk_nm[0],
        "Door_breakawayTorqueNm": brk_nm[1],
        "Tailgate_breakawayTorqueNm": brk_nm[2],
        "Hood_latchTorqueNm": max(24, int(round(brk_nm[0] * 0.032))),
        "Door_latchTorqueNm": max(28, int(round(brk_nm[1] * 0.034))),
        "Tailgate_latchTorqueNm": max(30, int(round(brk_nm[2] * 0.036))),
    }
    print(f"[6] Kumo-Relational (Parent Vehicle <-> Child Joints GNN): {rel_ms} ms | {rel_vram} MiB VRAM | joints={joint_preds}")
    receipts["models"]["kumo_relational_regressor"] = {
        "median_ms": rel_ms,
        "peak_vram_mib": rel_vram,
        "predicted_child_joint_torques": joint_preds,
    }
    del rel_model
    torch.cuda.empty_cache()

    # -------------------------------------------------------------------------
    # 6. Compile Predicted Integer-mm Trophy Pickup + Relational Joints -> Real .GLB!
    # -------------------------------------------------------------------------
    L = pred["lengthMm"]
    W = pred["widthMm"]
    WB = pred["wheelbaseMm"]
    TR = pred["tireRadiusMm"]
    TW = pred["tireWidthMm"]
    CY = max(TR - 60, pred["chassisBottomYMm"])
    BY = max(CY + 440, pred["beltlineYMm"])
    RY = max(BY + 480, pred["roofYMm"])
    HOOD = pred["hoodLenMm"]
    CAB = pred["cabLenMm"]
    REAR = pred["rearLenMm"]

    z_front = L // 2
    z_cowl = z_front - HOOD
    z_cab_back = z_cowl - CAB
    z_rear = -L // 2
    z_axle_f = WB // 2
    z_axle_r = -WB // 2
    half_w = W // 2
    track_x = half_w - TW // 2 + 24

    trophy_recipe = {
        "kolmo": 1,
        "name": "TabularDesertTrophyPickup",
        "units": "mm",
        "mats": {
            "primer": ["#8b5a3c", 0.76, 0.22],
            "chassis": ["#23262b", 0.65, 0.45],
            "rubber": ["#1b1d20", 0.88, 0.05],
            "rim": ["#b8bec8", 0.32, 0.78],
            "glass": ["#8ec5e8", 0.12, 0.10, 0.55],
            "rollbar": ["#e09f3e", 0.40, 0.55],
        },
        "extras": {
            "domain": "cars",
            "archetype": chosen_arch,
            "vibeBrief": "lifted rusty desert trophy pickup",
            "tabularPredictedMm": pred,
            "relationalJoints": joint_preds,
        },
        "bodies": [
            {
                "id": "Chassis",
                "motion": "fixed",
                "sockets": {
                    "Socket_DriverSeat": [-380, CY + 360, z_cowl - 520],
                    "Socket_DriverExit": [-(half_w + 420), 0, z_cowl - 520],
                    "wheel_fl": {"at": [track_x, TR, z_axle_f], "extras": {"ecctrl": {"radius": round(TR / 1000, 3), "width": round(TW / 1000, 3), "travel": round(pred["suspensionTravelMm"] / 1000, 3), "steer": True, "drive": True}}},
                    "wheel_fr": {"at": [-track_x, TR, z_axle_f], "extras": {"ecctrl": {"radius": round(TR / 1000, 3), "width": round(TW / 1000, 3), "travel": round(pred["suspensionTravelMm"] / 1000, 3), "steer": True, "drive": True}}},
                    "wheel_rl": {"at": [track_x, TR, z_axle_r], "extras": {"ecctrl": {"radius": round(TR / 1000, 3), "width": round(TW / 1000, 3), "travel": round(pred["suspensionTravelMm"] / 1000, 3), "steer": False, "drive": True}}},
                    "wheel_rr": {"at": [-track_x, TR, z_axle_r], "extras": {"ecctrl": {"radius": round(TR / 1000, 3), "width": round(TW / 1000, 3), "travel": round(pred["suspensionTravelMm"] / 1000, 3), "steer": False, "drive": True}}},
                },
                "solids": [
                    # Grounded tires at minY === 0 mm (`TR` radius at `y = TR`)
                    {"name": "TireF", "cyl": [TR, TR, TW], "at": [track_x, TR, z_axle_f], "rz": 90, "mat": "rubber", "mirror": "x"},
                    {"name": "RimF", "cyl": [int(TR * 0.56), int(TR * 0.56), TW + 12], "at": [track_x, TR, z_axle_f], "rz": 90, "mat": "rim", "mirror": "x"},
                    {"name": "TireR", "cyl": [TR, TR, TW], "at": [track_x, TR, z_axle_r], "rz": 90, "mat": "rubber", "mirror": "x"},
                    {"name": "RimR", "cyl": [int(TR * 0.56), int(TR * 0.56), TW + 12], "at": [track_x, TR, z_axle_r], "rz": 90, "mat": "rim", "mirror": "x"},
                    # Axles & suspension struts connecting wheels to chassis ladder frame (single connected island!)
                    {"name": "AxleBeamF", "cyl": [44, 44, track_x * 2], "at": [0, TR, z_axle_f], "rz": 90, "mat": "chassis"},
                    {"name": "AxleBeamR", "cyl": [48, 48, track_x * 2], "at": [0, TR, z_axle_r], "rz": 90, "mat": "chassis"},
                    {"name": "CoilStrutF", "cyl": [52, 46, (CY + 120) - TR], "y0": TR, "at": [track_x - 240, 0, z_axle_f], "mat": "rollbar", "mirror": "x"},
                    {"name": "CoilStrutR", "cyl": [52, 46, (CY + 120) - TR], "y0": TR, "at": [track_x - 240, 0, z_axle_r], "mat": "rollbar", "mirror": "x"},
                    # Main ladder spine + cab + open hollowBox cargo bed
                    {"name": "LadderFrame", "box": [W - 420, 160, L - 160], "y0": CY, "at": [0, 0, 0], "mat": "chassis"},
                    {"name": "FrontClipLower", "box": [W - 80, BY - CY - 90, HOOD - 40], "y0": CY + 90, "at": [0, 0, z_cowl + HOOD // 2], "mat": "primer"},
                    {"name": "SkidPlateFront", "box": [W - 260, 96, 320], "y0": CY - 24, "at": [0, 0, z_front - 140], "rx": -18, "mat": "rollbar"},
                    {"name": "CabLowerTub", "tub": [W - 40, BY - CY, CAB, 70], "y0": CY + 80, "at": [0, 0, z_cab_back + CAB // 2], "open": "+y", "mat": "primer"},
                    {"name": "CabRoof", "box": [W - 140, 72, int(CAB * 0.72)], "y0": RY - 72, "at": [0, 0, z_cab_back + int(CAB * 0.42)], "mat": "primer"},
                    {"name": "BPillar", "box": [92, (RY - 72) - (BY - 20), 120], "y0": BY - 20, "at": [(W - 220) // 2 - 46, 0, z_cab_back + 90], "mat": "primer", "mirror": "x"},
                    {"name": "Windshield", "width": W - 220, "mat": "glass", "sidePoly": [[z_cowl - 340, BY], [z_cowl - 20, BY], [z_cowl - 340, RY - 40]]},
                    {"name": "CargoBedTub", "tub": [W - 40, BY - CY - 40, REAR - 60, 65], "y0": CY + 80, "at": [0, 0, z_rear + 60 + (REAR - 60) // 2], "open": "+y", "mat": "primer"},
                    {"name": "ChaseRackHoop", "cyl": [38, 34, RY - BY + 44], "y0": BY, "at": [(W - 240) // 2, 0, z_cab_back - 160], "mat": "rollbar", "mirror": "x"},
                    {"name": "ChaseLightBar", "box": [W - 160, 68, 90], "y0": RY + 44, "at": [0, 0, z_cab_back - 160], "mat": "rollbar"},
                ],
            },
            {
                "id": "Hood",
                "mass": 24,
                "solids": [
                    {"name": "HoodSkin", "box": [W - 120, 56, HOOD - 90], "y0": BY + 4, "at": [0, 0, z_cowl + HOOD // 2], "mat": "primer"},
                    {"name": "BajaScoop", "box": [540, 74, int(HOOD * 0.52)], "y0": BY + 60, "at": [0, 0, z_cowl + HOOD // 2 + 40], "mat": "chassis"},
                ],
                "joint": {
                    "parent": "Chassis",
                    "kind": "revolute",
                    "pivot": [0, BY + 16, z_cowl + 50],
                    "axis": [1, 0, 0],
                    "rangeDeg": [-58, 0],
                    "latchNm": joint_preds["Hood_latchTorqueNm"],
                    "breakaway": {"maxTorqueNm": joint_preds["Hood_breakawayTorqueNm"]},
                },
            },
            {
                "id": "Tailgate",
                "mass": 21,
                "solids": [
                    {"name": "TailgatePanel", "box": [W - 180, BY - CY - 90, 58], "y0": CY + 88, "at": [0, 0, z_rear + 84], "mat": "primer"},
                ],
                "joint": {
                    "parent": "Chassis",
                    "kind": "revolute",
                    "pivot": [0, CY + 100, z_rear + 84],
                    "axis": [1, 0, 0],
                    "rangeDeg": [0, 95],
                    "latchNm": joint_preds["Tailgate_latchTorqueNm"],
                    "breakaway": {"maxTorqueNm": joint_preds["Tailgate_breakawayTorqueNm"]},
                },
            },
        ],
    }

    recipe_path = OUT_DIR / "tabular_desert_trophy_pickup.json"
    glb_path = OUT_DIR / "tabular_desert_trophy_pickup.glb"
    recipe_path.write_text(json.dumps(trophy_recipe, indent=2), encoding="utf-8")

    proc = subprocess.run(
        ["node", str(SWARM_DIR / "polyglot_khr3_proto.mjs"), "--compile", str(recipe_path), str(glb_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        print("COMPILE STDERR:", proc.stderr)
        print("COMPILE STDOUT:", proc.stdout)
        raise SystemExit(proc.returncode)

    glb_receipt = json.loads(proc.stdout)
    print(f"[7] Compiled & Verified Khronos Physics GLB: {glb_path} | ok={glb_receipt['ok']} | "
          f"compileMs={glb_receipt['compileMs']} ms | bytes={glb_receipt['bytes']} | "
          f"tris={glb_receipt['triangles']} | bodies={glb_receipt['bodies']} | "
          f"colliders={glb_receipt['colliders']} | joints={glb_receipt['joints']} | "
          f"breakaways={glb_receipt['breakaways']} | minY={glb_receipt['minYMm']} mm | "
          f"islands={glb_receipt['islandCount']}")

    receipts["end_to_end_glb"] = glb_receipt
    receipt_json_path = OUT_DIR / "live_tabular_benchmark_receipts.json"
    receipt_json_path.write_text(json.dumps(receipts, indent=2), encoding="utf-8")
    print(f"\nSaved full live GPU + ONNX + GLB receipts -> {receipt_json_path}")


if __name__ == "__main__":
    main()
