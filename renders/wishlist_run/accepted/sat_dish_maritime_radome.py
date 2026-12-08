"""Fiberglass dome marine satellite radome pod with four-leg mount."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
WHITE = ("plastic", "#E2E0D8")


def build():
    parts = []
    # Flanged four-leg steel mount (1100 x 1100 x 240)
    for i, (lx, ly) in enumerate([(-480, -480), (480, -480), (-480, 480), (480, 480)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"mount_leg_{i}", 140, 140, 240), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mount_deck", 1100, 1100, 40), *STEEL), z=200))

    # Smooth white hemispherical radome shell (d=1100, h=1140 -> z=240..1380)
    with s3d.facets(20):
        dome = s3d.dome("radome_shell", 1100, 1140)
        parts.append(s3d.at(s3d.material(dome, *WHITE), z=240))

    # Lower cable gland
    parts.append(s3d.at(s3d.material(s3d.box("cable_gland", 120, 120, 120), *STEEL), x=0, y=-520, z=240))

    return s3d.assembly("sat_dish_maritime_radome", *parts)
