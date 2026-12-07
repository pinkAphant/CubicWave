"""Keldagrim dwarven foundry furnace with brass pressure rings (1540x1420x2220mm)."""
import sand3d as s3d

BODY_MAT = ('steel', '#434852')
BASE_MAT = ('rock', '#5B5E66')
FIRE_MAT = ('light', '#FF7824')
TRIM_MAT = ('brass', '#D4A84A')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1540, 1420, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 954, 260, 70), y=-770, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    with s3d.facets(20):
        drum_raw = s3d.at(s3d.cylinder("foundry_drum", 1293, 1120), z=260)
        mouth = s3d.at(s3d.box("foundry_mouth", 480, 500, 460), y=-554, z=320)
        parts.append(s3d.material(s3d.cut(drum_raw, mouth), *BODY_MAT))
        for i, bz in enumerate((420, 860, 1280)):
            ring = s3d.at(s3d.torus("brass_ring_%d" % i, 1324, 34), z=bz)
            parts.append(s3d.material(ring, *TRIM_MAT))
        cone_top = s3d.at(s3d.cone("foundry_cone", 1180, 440, 360), z=1380)
        stack = s3d.at(s3d.tube("foundry_stack", 360, 250, 420), z=1820)
        parts.extend([s3d.material(cone_top, *BASE_MAT), s3d.material(stack, *BODY_MAT)])
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_keldagrim_dwarven", *parts)
