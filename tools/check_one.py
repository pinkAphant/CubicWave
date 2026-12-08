"""Fast per-piece check: python check_one.py <id> [id...]"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kolmogorov_mini3d as m3d

SPECS = {
    "blind_vertical_patio_2400": ([2420, 120, 2140], ["slats_slide"], 1120),
    "curtain_cafe_kitchen_1200": ([1220, 95, 760], ["curtain_l", "curtain_r"], 740),
    "curtain_drape_bedroom_1400": ([1460, 145, 2120], ["curtain_l", "curtain_r"], 980),
    "curtain_drape_sheer_2400": ([2460, 145, 2260], ["curtain_l", "curtain_r"], 1240),
    "curtain_drape_velvet_1900": ([1960, 155, 2320], ["curtain_l", "curtain_r"], 1160),
    "curtain_rod_brass_1400": ([1460, 115, 76], [], 380),
    "curtain_rod_steel_double_2000": ([2060, 155, 80], [], 440),
    "curtain_valance_box_1600": ([1620, 150, 280], [], 380),
    "plant_aloe_vera_ceramic": ([280, 280, 360], [], 680),
    "plant_cactus_column_terracotta": ([380, 340, 1180], [], 960),
    "plant_cactus_trio_counter": ([340, 140, 210], [], 640),
    "plant_pothos_wall_pocket": ([260, 170, 520], [], 820),
}

OUT = Path(__file__).resolve().parent.parent / "out_sand3d_hf"

for pid in sys.argv[1:]:
    dims, joints, budget = SPECS[pid]
    res = m3d.run_compile_check(OUT / f"{pid}.py", OUT / "_tmp_check.glb",
                                dims_mm=dims, joints=joints)
    tris = res.get("tris") or res.get("tri_count") or 0
    ok = bool(res.get("ok")) and tris <= budget
    probs = [] if res.get("ok") else res.get("problems", ["compile_failed"])
    if res.get("ok") and tris > budget:
        probs = [f"tris {tris} > {budget}"]
    print(("PASS " if ok else "FAIL ") + pid + (f" tris={tris}" if res.get("ok") else ""))
    for p in probs:
        print("   -", p)
    (OUT / f"_tmp_check.glb").unlink(missing_ok=True)
