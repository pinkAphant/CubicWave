"""sd_yard_inflatable_giant_waving_ghost — 1100x950x2250 mm glowing yard inflatable ghost.

Weighted rubber blower base ring, bulbous layered fabric ghost torso (facets(12)),
raised waving stubby arms, and an internal cool-white glow.
"""
import sand3d as s3d

RUBBER = ("rubber", "#262A30")
FABRIC = ("fabric", "#F2F4F8")
GLOW = ("light", "#D8F0FF")

WIDTH, DEPTH, HEIGHT = 1100, 950, 2250


def build():
    parts = []
    with s3d.facets(12):
        # weighted blower base ring seated at z=0
        base = s3d.at(s3d.material(s3d.tube("blower_base_ring", 760, 560, 140), *RUBBER), z=0)
        parts.append(base)

        # bulbous layered ghost torso: skirt flare, belly, head dome
        skirt = s3d.at(s3d.material(s3d.cone("ghost_skirt", 700, 420, d2=820), *FABRIC), z=140)
        belly = s3d.at(s3d.material(s3d.sphere("ghost_belly", 820), *FABRIC), z=520)
        head = s3d.at(s3d.material(s3d.sphere("ghost_head", 620), *FABRIC), z=1180)
        parts += [skirt, belly, head]

        # raised waving stubby arms reaching the 1100 mm width
        for side, sx in (("left", -1), ("right", 1)):
            arm = s3d.at(s3d.material(s3d.cylinder(f"waving_arm_{side}", 170, 320), *FABRIC),
                         x=sx * 420, z=1000, ry=sx * 65)
            parts.append(arm)

        # internal glow core
        glow = s3d.at(s3d.material(s3d.sphere("ghost_glow_core", 420), *GLOW), z=760)
        parts.append(glow)

    return s3d.assembly("sd_yard_inflatable_giant_waving_ghost", *parts)
