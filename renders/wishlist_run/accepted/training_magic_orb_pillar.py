"""Arcane Spell-Target Pillar 520x520x1580 mm seated at z=0: carved marble plinth, brass ring cradling a floating cyan mana target sphere."""
import sand3d as s3d

MARBLE = ("marble", "#cfc8bc")
BRASS = ("brass", "#d8a84e")
MANA = ("light", "#48d8ff")


def build():
    with s3d.facets(10):
        plinth = s3d.at(s3d.material(s3d.box("marble_plinth", 520, 520, 120), *MARBLE), z=0)
        shaft = s3d.at(s3d.material(s3d.box("marble_shaft", 300, 300, 900), *MARBLE), z=120)
        cap = s3d.at(s3d.material(s3d.box("marble_cap", 420, 420, 80), *MARBLE), z=1020)
        ring = s3d.at(s3d.material(s3d.torus("brass_ring", 340, 40), *BRASS), z=1100)
        orb = s3d.at(s3d.material(s3d.sphere("mana_orb", 240), *MANA), z=1340)
    return s3d.assembly("training_magic_orb_pillar", plinth, shaft, cap, ring, orb)
