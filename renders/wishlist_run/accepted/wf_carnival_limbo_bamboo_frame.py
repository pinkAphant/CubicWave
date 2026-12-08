"""Notched bamboo limbo-dance frame with twin pegged uprights and colorful crossbar."""
import sand3d as s3d

PINE = ("pine", "#B89458")
FABRIC = ("fabric", "#E0287A")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    # Weighted bases at z=0
    for side, sx in [("left", -750), ("right", 750)]:
        base = s3d.at(s3d.material(s3d.box(f"weighted_base_{side}", 150, 480, 48), *PINE), x=sx, z=0)
        parts.append(base)

    # Twin notched bamboo uprights (z=48..1550)
    for side, sx in [("left", -750), ("right", 750)]:
        upright = s3d.at(s3d.material(s3d.box(f"bamboo_upright_{side}", 64, 64, 1502), *PINE), x=sx, z=48)
        parts.append(upright)
        # Pegged brass collar notches
        for nz in (420, 780, 1140):
            peg = s3d.at(s3d.material(s3d.box(f"notch_peg_{side}_{nz}", 84, 24, 24), *BRASS), x=sx, z=nz)
            parts.append(peg)

    # Colorful fabric horizontal crossbar spanning between uprights at z=1420..1480
    crossbar = s3d.at(s3d.material(s3d.box("limbo_crossbar", 1500, 56, 60), *FABRIC), x=0, z=1420)
    parts.append(crossbar)

    return s3d.assembly("wf_carnival_limbo_bamboo_frame", *parts)
