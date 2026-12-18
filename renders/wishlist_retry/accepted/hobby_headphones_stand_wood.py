"""Curved walnut omega headphone stand holding over-ear studio headphones."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4427")
LEATHER = ("leather", "#23262C")
ALUM = ("aluminium", "#C8D0D8")


def build():
    parts = []
    # Weighted walnut base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 150, 130, 24), *WALNUT), z=0))

    # Curved walnut omega arch rising to z=260
    with s3d.facets(8):
        arch = s3d.wire("walnut_omega_arch", [
            (-56, 0, 24),
            (-56, 0, 140),
            (-42, 0, 210),
            (0, 0, 244),
            (42, 0, 210),
            (56, 0, 140),
            (56, 0, 24),
        ], 18)
        parts.append(s3d.material(arch, *WALNUT))

    # Leather headband cushion resting on top of arch
    parts.append(s3d.at(s3d.material(s3d.box("leather_headband", 96, 34, 16), *LEATHER), z=244))

    # Aluminium yokes + leather earcups
    for side, sx in [("left", -56), ("right", 56)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"alum_yoke_{side}", 12, 24, 64), *ALUM), x=sx, z=110))
        with s3d.facets(8):
            cup = s3d.cylinder(f"leather_earcup_{side}", 76, 28)
            parts.append(s3d.at(s3d.material(cup, *LEATHER), x=sx - 14 if sx < 0 else sx + 14, z=110, ry=90 if sx < 0 else -90))

    return s3d.assembly("hobby_headphones_stand_wood", *parts)
