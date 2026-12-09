"""Astral Rune Altar with crescent-stepped floor ring and twin astral horns (1380x1380x1620 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#CFD6E0")
SLATE = ("rock", "#3A3F4E")
GLOW = ("light", "#C478FF")


def build():
    parts = []
    with s3d.facets(12):
        # Crescent-stepped floor ring (1380 x 1380 x 120)
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_step_1", 1380, 60), *SLATE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_step_2", 1120, 60), *MARBLE), z=60))

        # Central star-etched altar stone (680 x 680 x 620)
        parts.append(s3d.at(s3d.material(s3d.box("altar_plinth", 680, 680, 120), *SLATE), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("altar_stone", 520, 520, 500), *MARBLE), z=240))
        parts.append(s3d.at(s3d.material(s3d.box("altar_top", 620, 620, 80), *MARBLE), z=740))
        parts.append(s3d.at(s3d.material(s3d.box("star_inlay", 220, 220, 24), *GLOW), z=820))

        # Twin sweeping astral crescent horns (z = 820 .. 1620)
        for side, sx in [("left", -1), ("right", 1)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_base_{side}", 140, 140, 260), *SLATE), x=sx * 240, z=820))
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_mid_{side}", 110, 110, 320), *GLOW), x=sx * 280, z=1080, ry=sx * 14))
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_tip_{side}", 70, 70, 240), *GLOW), x=sx * 340, z=1380, ry=sx * 28))

    return s3d.assembly("rune_altar_astral_crescent", *parts)
