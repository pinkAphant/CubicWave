"""Shenmue PS2-style tea_garden sliding door entry seated at z=0: bamboo (#b5a167) and dark bronze (#4a3d2e) real wooden sliding entry door frame with glass panes, threshold step, and hanging noren awning. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BAMBOO = ("oak", "#B5A167")
BRONZE = ("steel", "#4A3D2E")
PAPER = ("fabric", "#E8E0C8")
TEAL = ("fabric", "#2E6E68")
GLASS = ("glass", "#C8E0DC")


def build():
    parts = []
    # Threshold step + flanking door posts + lintel
    parts.append(s3d.at(s3d.material(s3d.box("threshold_step", 450, 1600, 40), *BRONZE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 120, 120, 2110), *BAMBOO), x=0, y=-740, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 120, 120, 2110), *BAMBOO), x=0, y=740, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("lintel_beam", 140, 1600, 120), *BRONZE), x=0, z=2030))

    # Sliding shoji door panels with glass panes
    for side, py in (("l", -380), ("r", 380)):
        parts.append(s3d.at(s3d.material(s3d.box(f"door_bot_{side}", 40, 720, 420), *BAMBOO), x=0, y=py, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_glass_{side}", 20, 640, 1420), *GLASS), x=0, y=py, z=460))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_top_{side}", 40, 720, 150), *BAMBOO), x=0, y=py, z=1880))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_kick_{side}", 50, 720, 120), *BRONZE), x=0, y=py, z=40))

    # Hanging noren awning curtain
    parts.append(s3d.at(s3d.material(s3d.box("noren_awning", 30, 1360, 420), *TEAL), x=0, y=0, z=1610))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"noren_slit_{i}", 36, 24, 320), *PAPER), x=0, y=-420 + i * 420, z=1650))

    return s3d.assembly("shenmue_tea_sliding_door_entry", *parts)
