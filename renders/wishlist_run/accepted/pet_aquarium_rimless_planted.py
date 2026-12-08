"""Rimless ultra-clear planted freshwater aquarium with driftwood and LED bar (600x320x380 mm)."""
import sand3d as s3d

GLASS = ("glass", "#d8f2fa")
SAND = ("sand", "#b59c78")
BARK = ("bark", "#5a3820")
LEAF = ("leaf", "#248a3e")
LIGHT = ("light", "#eef8ff")


def build():
    parts = []
    # 4 mm glass walls (outer 600 x 320)
    parts.append(s3d.material(s3d.box("glass_front", 600, 4, 380), *GLASS))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 600, 4, 380), *GLASS), y=316))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 4, 312, 380), *GLASS), x=-298))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 4, 312, 380), *GLASS), x=298))
    parts.append(s3d.at(s3d.material(s3d.box("glass_floor", 592, 312, 4), *GLASS), z=0))
    # Sand substrate bed
    parts.append(s3d.at(s3d.material(s3d.box("sand_bed", 592, 312, 40), *SAND), z=4))
    # Driftwood branch
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("driftwood_trunk", 34, 220), *BARK), x=-120, z=44, ry=25))
        parts.append(s3d.at(s3d.material(s3d.cylinder("driftwood_branch", 20, 120), *BARK), x=-60, z=120, ry=-35))
    # Aquatic plant tufts
    with s3d.facets(6):
        for i, (px, py, ph) in enumerate(((120, 60, 180), (180, -40, 140), (60, -60, 120), (-200, 40, 150))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"plant_{i}", 40, ph, d2=8), *LEAF), x=px, y=py, z=44))
    # Clip-on LED bar
    parts.append(s3d.at(s3d.material(s3d.box("led_bar", 300, 24, 16), *LIGHT), y=140, z=364))
    parts.append(s3d.at(s3d.material(s3d.box("led_clip", 24, 40, 30), *BARK), x=140, y=140, z=350))
    return s3d.assembly("pet_aquarium_rimless_planted", *parts)
