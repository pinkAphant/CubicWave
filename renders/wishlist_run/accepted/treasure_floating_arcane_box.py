"""Levitating Arcane Lockbox 560x560x920 mm seated at z=0: marble rune pad, light beam, hovering brass puzzle-cube chest."""
import sand3d as s3d

MARBLE = ("marble", "#323644")
BRASS = ("brass", "#E2B44C")
GLOW = ("light", "#A858FF")


def build():
    with s3d.facets(8):
        pad = s3d.at(s3d.material(s3d.cylinder("rune_pad", 560, 60), *MARBLE), z=0)
        beam = s3d.at(s3d.material(s3d.cylinder("arcane_beam", 120, 260), *GLOW), z=60)
        chest = s3d.at(s3d.material(s3d.box("arcane_chest", 420, 420, 340), *BRASS), z=320)
        lid = s3d.at(s3d.material(s3d.box("arcane_lid", 440, 440, 120), *BRASS), z=660)
        lock = s3d.at(s3d.material(s3d.box("arcane_lock", 90, 40, 110), *GLOW), y=-220, z=600)
        parts = [pad, beam, chest, lid, lock]
        for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_strap_{i}", 40, 40, 460), *BRASS), x=sx * 210, y=sy * 210, z=320))
    return s3d.assembly("treasure_floating_arcane_box", *parts)
