"""Rust C12 sandstorm skin mixing table seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAN = ("birch", "#c8b08a")
OLIVE = ("painted_metal", "#555d42")
STEEL = ("brushed_steel", "#aeb5bc")
GLASS = ("glass", "#d8ecef")
CHEM = ("plastic", "#d9822b")
CERAMIC = ("ceramic", "#b8a890")

WIDTH = 1300
DEPTH = 700
BENCH_H = 900


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 60, 60, BENCH_H - 40), *OLIVE), x=sx * (WIDTH / 2 - 50), y=sy * (DEPTH / 2 - 50), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", WIDTH - 100, DEPTH - 100, 30), *TAN), z=220))
        parts.append(s3d.at(s3d.material(s3d.box("worktop", WIDTH, DEPTH, 40), *TAN), z=BENCH_H - 40))
        parts.append(s3d.at(s3d.material(s3d.box("backsplash", WIDTH, 30, 180), *OLIVE), y=DEPTH / 2 - 15, z=BENCH_H))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mortar_bowl", 180, 120), *CERAMIC), x=-350, y=-40, z=BENCH_H))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flask_a", 110, 220), *GLASS), x=120, y=40, z=BENCH_H))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flask_b", 90, 170), *CHEM), x=300, y=-60, z=BENCH_H))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reagent_jar", 120, 160), *GLASS), x=-120, y=120, z=250))
    return s3d.assembly("c12_sandstorm_mixing_table", *parts)
