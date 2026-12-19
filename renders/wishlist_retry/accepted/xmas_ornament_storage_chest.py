"""Open divided red velvet chest holding nine gold Christmas baubles."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 440, 340, 340
RED = ("velvet", "#b82525")
GOLD = ("glass", "#d4af37")
CARDBOARD = ("birch", "#c8a97e")


def build():
    parts = []
    body_outer = s3d.at(s3d.material(s3d.box("open_velvet_storage_box", 440, 340, 220), *RED), z=0)
    cavity = s3d.at(s3d.box("storage_cavity_tool", 400, 300, 200), z=20)
    parts.append(s3d.cut(body_outer, cavity))
    for i, x in enumerate((-68, 68)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cardboard_divider_x_{i}", 10, 300, 120), *CARDBOARD), x=x, z=20))
    for i, y in enumerate((-50, 50)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cardboard_divider_y_{i}", 400, 10, 120), *CARDBOARD), y=y, z=20))
    with s3d.facets(8):
        for i in range(3):
            for j in range(3):
                parts.append(s3d.at(s3d.material(s3d.sphere(f"gold_ornament_{i}_{j}", 76), *GOLD), x=(i - 1) * 136, y=(j - 1) * 100, z=20))
    lid = s3d.at(s3d.material(s3d.box("lift_open_lid", 440, 340, 20), *RED), z=320)
    lid_group = s3d.group("lid_lift_group", lid)
    s3d.joint("lid_lift", lid_group, on=s3d.bbox(parts[0], "+Z"), kind="revolute", axis="X", range=(0, 100))
    return s3d.assembly("xmas_ornament_storage_chest", *parts, lid_group)
