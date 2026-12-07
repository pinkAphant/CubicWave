"""Lumbridge beehive clay smithing furnace with flue chimney (1360x1280x1980mm)."""
import sand3d as s3d

BODY_MAT = ('ceramic', '#9C6B4E')
BASE_MAT = ('rock', '#6A6660')
FIRE_MAT = ('light', '#FF6B1A')
TRIM_MAT = ('steel', '#34373D')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1360, 1280, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 843, 260, 70), y=-700, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    with s3d.facets(20):
        dome_raw = s3d.at(s3d.dome("beehive_dome_raw", 1169, 1020), z=260)
        mouth = s3d.at(s3d.box("hearth_mouth", 460, 460, 440), y=-489, z=320)
        dome = s3d.cut(dome_raw, mouth)
        flue = s3d.at(s3d.tube("chimney_flue", 340, 220, 720), z=1200)
        cap = s3d.at(s3d.cone("flue_cap", 440, 120, 260), z=1860)
        parts.extend([s3d.material(dome, *BODY_MAT), s3d.material(flue, *BODY_MAT), s3d.material(cap, *TRIM_MAT)])
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_lumbridge_clay", *parts)
