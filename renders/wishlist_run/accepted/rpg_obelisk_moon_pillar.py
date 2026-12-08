"""Lunar Moonstone Pillar 880x880x2350 mm: stepped base, tapered shaft, twin brass crescent cradles, glowing moon orb."""
import sand3d as s3d

MARBLE = ("marble", "#cfd8e4")
BRASS = ("brass", "#c8b888")
MOON = ("light", "#e8f4ff")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.box("step_base", 880, 880, 160), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.box("step_crown", 620, 620, 120), *MARBLE), z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("shaft", 340, 1500, d2=220), *MARBLE), z=280))
        parts.append(s3d.at(s3d.material(s3d.sphere("moon_orb", 340), *MOON), z=1900))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"crescent_arm_{sx}", 60, 60, 420), *BRASS),
                                x=sx * 220, z=1780))
            parts.append(s3d.at(s3d.material(s3d.box(f"crescent_tip_{sx}", 120, 60, 60), *BRASS),
                                x=sx * 170, z=2180))
    return s3d.assembly("rpg_obelisk_moon_pillar", *parts)
