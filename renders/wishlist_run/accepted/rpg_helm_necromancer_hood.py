"""Necromancer Horned Hood 280x310x390 mm seated at z=0: draped dark fabric cowl over a steel half-mask with twin twisted plastic ram horns."""
import sand3d as s3d

FABRIC = ("fabric", "#22202A")
STEEL = ("steel", "#383C44")
BONE = ("plastic", "#CFC8B8")


def build():
    parts = []
    with s3d.facets(8):
        # draped cowl: flared skirt, hood dome, pointed peak
        skirt = s3d.at(s3d.material(s3d.cone("cowl_skirt", 280, 120, d2=200), *FABRIC), z=0)
        dome = s3d.at(s3d.material(s3d.sphere("hood_dome", 220), *FABRIC), z=110)
        peak = s3d.at(s3d.material(s3d.cone("hood_peak", 150, 130, d2=20), *FABRIC), z=260)
        parts += [skirt, dome, peak]
        # steel half-mask protruding from the cowl front
        mask = s3d.at(s3d.material(s3d.box("steel_half_mask", 150, 60, 110), *STEEL), y=-125, z=150)
        parts.append(mask)
        # twin twisted ram horns rising from the temples
        for sx in (-1, 1):
            horn = s3d.at(s3d.material(s3d.cone(f"ram_horn_{sx}", 56, 150, d2=16), *BONE),
                          x=sx * 95, y=-20, z=240, ry=sx * 25)
            parts.append(horn)
    return s3d.assembly("rpg_helm_necromancer_hood", *parts)
