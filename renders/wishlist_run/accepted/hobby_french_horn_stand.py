"""Coiled double French horn resting on a padded floor stand."""
import sand3d as s3d

BRASS = ("brass", "#e5b83b")
STEEL = ("steel", "#23262c")
VELVET = ("velvet", "#2b2d33")


def build():
    parts = []
    with s3d.facets(8):
        # Padded floor stand seated at z=0
        base = s3d.at(s3d.material(s3d.box("stand_base", 220, 180, 24), *STEEL), z=0)
        post = s3d.at(s3d.material(s3d.box("stand_post", 44, 44, 220), *STEEL), x=60, z=24)
        cradle = s3d.at(s3d.material(s3d.box("stand_cradle", 160, 120, 28), *VELVET), x=20, z=244)
        parts.extend([base, post, cradle])

        # Coiled brass tubing (main outer coil + inner coil)
        coil_outer = s3d.at(s3d.material(s3d.torus("horn_coil_outer", 260, 26), *BRASS), x=-20, y=0, z=360, rx=90)
        coil_inner = s3d.at(s3d.material(s3d.torus("horn_coil_inner", 150, 22), *BRASS), x=-20, y=-14, z=360, rx=90)
        parts.extend([coil_outer, coil_inner])

        # Wide flared bell (stepped cone)
        bell = s3d.at(s3d.material(s3d.cone("horn_bell", 64, 140, d2=190), *BRASS), x=110, y=0, z=360, ry=90)
        parts.append(bell)

        # 4 rotary valve paddles
        for i in range(4):
            vx = -60 + i * 34
            valve = s3d.at(s3d.material(s3d.box(f"valve_paddle_{i}", 24, 44, 44), *BRASS), x=vx, y=-110, z=340)
            parts.append(valve)

    return s3d.assembly("hobby_french_horn_stand", *parts)
