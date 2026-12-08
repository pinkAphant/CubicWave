"""Stylized red carpet premiere arch with fluted brass columns and marquee."""
import sand3d as s3d

WIDTH = 2400
DEPTH = 620
HEIGHT = 2650
BRASS = ("brass", "#d4a83a")
RED = ("velvet", "#b81f32")
MARQUEE = ("light", "#ffe498")
DARK = ("painted_metal", "#24252a")


def build():
    parts = []
    with s3d.facets(12):
        for side, x in (("left", -1020), ("right", 1020)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fluted_column_{side}", 180, 2200), *BRASS), x=x, z=0))
            for i in range(6):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"column_flute_{side}_{i}", 24, 2100), *BRASS), x=x + 82, z=50, ry=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"column_plinth_{side}", 260, 260, 100), *DARK), x=x, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"column_capital_{side}", 260, 260, 100), *BRASS), x=x, z=2200))
        parts.append(s3d.at(s3d.material(s3d.box("marquee_arch_beam", WIDTH, 220, 220), *DARK), z=2300))
        parts.append(s3d.at(s3d.material(s3d.box("illuminated_marquee_face", 2200, 30, 150), *MARQUEE), y=-125, z=2330))
        parts.append(s3d.at(s3d.material(s3d.box("marquee_crown", 2200, 260, 130), *BRASS), z=2520))
    parts.append(s3d.at(s3d.material(s3d.box("red_carpet_runner", 1800, DEPTH, 20), *RED), z=0))
    return s3d.assembly("ev_red_carpet_gold_rope_arch", *parts)
