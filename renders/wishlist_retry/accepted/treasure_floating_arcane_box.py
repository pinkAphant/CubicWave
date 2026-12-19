"""Levitating Arcane Lockbox 560x560x920 mm seated at z=0: marble rune pad, violet beam, hovering brass puzzle-cube chest."""
import sand3d as s3d

MARBLE = ("marble", "#323644")
BRASS = ("brass", "#E2B44C")
GLOW = ("light", "#A858FF")


def build():
    with s3d.facets(8):
        pad = s3d.at(s3d.material(s3d.cylinder("rune_pad", 560, 60), *MARBLE), z=0)
        beam = s3d.at(s3d.material(s3d.cylinder("arcane_beam", 120, 260), *GLOW), z=60)
        chest = s3d.at(s3d.material(s3d.box("arcane_chest", 420, 420, 320), *BRASS), z=320)
        lid = s3d.at(s3d.material(s3d.box("arcane_lid", 440, 440, 100), *BRASS), z=640)
        crown = s3d.at(s3d.material(s3d.cone("arcane_crown", 200, 180, d2=40), *GLOW), z=740)
    return s3d.assembly("treasure_floating_arcane_box", pad, beam, chest, lid, crown)
