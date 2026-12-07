"""Small low-poly deterministic furniture library for furnished RCI recipes."""
from __future__ import annotations

import sand3d as s3d

WOOD = ("pine", "#806247")
DARK_WOOD = ("pine", "#513d31")
FABRIC = ("fabric", "#667b78")
METAL = ("painted_metal", "#59636a")
LIGHT_METAL = ("steel", "#9aa2a4")
CRATE = ("pine", "#a48252")
WHITE = ("ceramic", "#ddd9ce")


def _box(name, w, d, h, x, y, z, material):
    return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z),
                        material[0], color=material[1])


def _four_legs(parts, w, d, height, size=70, inset=70, material=METAL):
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(_box("leg", size, size, height,
                              sx * (w / 2 - inset), sy * (d / 2 - inset), 0, material))


def _table_like(w, d, h, material=WOOD, bench=False):
    top_t = 60 if bench else 45
    parts = [_box("top", w, d, top_t, 0, 0, h - top_t, material)]
    _four_legs(parts, w, d, h - top_t, material=material)
    if bench:
        parts.append(_box("lower_shelf", w - 140, d - 100, 35, 0, 0, 180, METAL))
        parts.append(_box("pegboard", w, 35, 350, 0, d / 2 - 20, h, METAL))
    return parts


def build_furniture(item):
    """Build at a metric floor pose. Item dimensions are the unrotated source size."""
    kind = item["kind"]
    w, d, h = item["size_mm"]
    parts = []
    if kind == "bed":
        parts += [
            _box("bed_base", w, d, 260, 0, 0, 0, DARK_WOOD),
            _box("mattress", w - 80, d - 100, 260, 0, -30, 260, WHITE),
            _box("headboard", w, 70, h - 520, 0, d / 2 - 35, 520, WOOD),
            _box("pillow", w * 0.65, 330, 120, 0, d / 2 - 300, 520, FABRIC),
        ]
    elif kind in ("table", "desk"):
        parts = _table_like(w, d, h, WOOD)
        if kind == "desk":
            parts.append(_box("drawer", 360, d - 100, 220, w / 2 - 250, 0, h - 280, METAL))
    elif kind == "workbench":
        parts = _table_like(w, d, h, METAL, bench=True)
    elif kind == "chair":
        parts = [_box("seat", w, d, 60, 0, 0, 450, WOOD)]
        _four_legs(parts, w, d, 450, size=50, inset=50, material=WOOD)
        parts.append(_box("back", w, 55, h - 510, 0, d / 2 - 30, 510, WOOD))
    elif kind in ("counter", "cabinet", "locker"):
        parts = [_box("carcass", w, d, h - 80, 0, 0, 0, METAL if kind == "locker" else WOOD)]
        parts.append(_box("top", w + 30, d + 30, 80, 0, 0, h - 80,
                          LIGHT_METAL if kind == "counter" else WOOD))
        split = 2 if w > 900 else 1
        for i in range(split):
            x = -w / 2 + (i + 0.5) * w / split
            parts.append(_box("door_panel", w / split - 35, 25, h - 180,
                              x, -d / 2 - 12, 70, LIGHT_METAL if kind == "locker" else DARK_WOOD))
    elif kind == "shelf":
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(_box("upright", 45, 45, h, sx * (w / 2 - 25),
                                  sy * (d / 2 - 25), 0, METAL))
        for z in (50, int(h * 0.35), int(h * 0.67), h - 45):
            parts.append(_box("shelf", w, d, 45, 0, 0, z, WOOD))
    elif kind == "crate":
        parts = [_box("crate_body", w, d, h, 0, 0, 0, CRATE)]
        for z in (60, h - 100):
            parts.append(_box("crate_band", w + 20, d + 20, 55, 0, 0, z, DARK_WOOD))
    elif kind == "sofa":
        parts = [
            _box("sofa_base", w, d, 300, 0, 0, 120, FABRIC),
            _box("sofa_back", w, 180, h - 320, 0, d / 2 - 90, 320, FABRIC),
            _box("sofa_seat", w - 240, d - 220, 160, 0, -60, 420, WHITE),
        ]
        for sx in (-1, 1):
            parts.append(_box("sofa_arm", 120, d, h - 220, sx * (w / 2 - 60), 0, 220, FABRIC))
    elif kind == "booth":
        parts = [
            _box("booth_bench", w, 420, 450, 0, -d / 2 + 210, 0, FABRIC),
            _box("booth_back", w, 140, h - 450, 0, -d / 2 + 70, 450, FABRIC),
            _box("booth_table", w - 200, d - 550, 60, 0, 170, 690, WHITE),
        ]
        parts.append(_box("table_pedestal", 120, 120, 690, 0, 170, 0, METAL))
    elif kind == "pallet":
        for x in (-w / 2 + 100, 0, w / 2 - 100):
            parts.append(_box("pallet_runner", 120, d, 100, x, 0, 0, DARK_WOOD))
        for i in range(5):
            parts.append(_box("pallet_slat", w, d / 7, 50, 0,
                              -d / 2 + (i + 0.5) * d / 5, 100, CRATE))
    elif kind == "bench":
        parts = [_box("bench_seat", w, d, 80, 0, 0, h - 80, WOOD)]
        _four_legs(parts, w, d, h - 80, size=80, inset=100, material=METAL)
    else:
        raise ValueError(f"Unknown furniture kind {kind}")
    group = s3d.group(item["id"], *parts)
    return s3d.at(group, x=item["at_mm"][0], y=item["at_mm"][1], z=item["at_mm"][2],
                  rz=item.get("yaw", 0))
