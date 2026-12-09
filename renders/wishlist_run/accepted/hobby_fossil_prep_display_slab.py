"""Mounted ammonite fossil rock matrix on brass easel stand (210x150x140 mm)."""
import sand3d as s3d

ROCK = ("rock", "#9C9484")
SHELL = ("rock", "#6E5A44")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    # Brass wire easel stand seated at z=0
    base_bar = s3d.at(s3d.material(s3d.box("brass_stand_base", 140, 90, 12), *BRASS), z=0)
    leg_l = s3d.at(s3d.material(s3d.box("brass_stand_leg_l", 12, 12, 48), *BRASS), x=-55, y=0, z=12)
    leg_r = s3d.at(s3d.material(s3d.box("brass_stand_leg_r", 12, 12, 48), *BRASS), x=55, y=0, z=12)
    parts.extend([base_bar, leg_l, leg_r])

    # Irregular stone matrix slab
    with s3d.facets(8):
        slab = s3d.at(s3d.material(s3d.cylinder("fossil_matrix_slab", 150, 36), *ROCK), y=18, z=58, rx=90)
        # Coiled ammonite spiral shell relief built from 6 stepped segments
        shell_segs = []
        for i in range(6):
            ang = i * 52
            rad = 18 + i * 8
            sx = int(rad * __import__("math").cos(__import__("math").radians(ang)))
            sz = 92 + int(rad * __import__("math").sin(__import__("math").radians(ang)))
            seg = s3d.at(
                s3d.material(s3d.cylinder(f"ammonite_coil_{i}", 26 + i * 4, 16), *SHELL),
                x=sx, y=-14, z=sz, rx=90,
            )
            shell_segs.append(seg)

    parts.append(slab)
    parts.extend(shell_segs)
    return s3d.assembly("hobby_fossil_prep_display_slab", *parts)
