"""Hammered copper Moscow Mule mug with brass handle and ice cubes."""
import sand3d as s3d

COPPER = ("copper", "#C47642")
BRASS = ("brass", "#C9A24B")
SNOW = ("snow", "#EEF8FC")


def build():
    with s3d.facets(12):
        # Hollowed hammered copper mug (96 mm dia x 104 mm tall)
        outer = s3d.cylinder("mug_outer", 96, 104)
        inner = s3d.at(s3d.cylinder("mug_inner", 80, 92), z=12)
        mug = s3d.material(s3d.cut(outer, inner), *COPPER)

        # Brass handle on +X side (reaches x=+120 -> total X = 216 mm)
        h_top = s3d.at(s3d.box("handle_top", 32, 14, 14), x=104, z=76)
        h_bot = s3d.at(s3d.box("handle_bot", 32, 14, 14), x=104, z=24)
        h_vert = s3d.at(s3d.box("handle_vert", 14, 14, 66), x=113, z=24)
        handle = s3d.material(s3d.join(h_top, h_bot, h_vert), *BRASS)

        # Snow-white ice cubes resting inside the mug cavity
        cubes = []
        for i, (cx, cy) in enumerate(((-16, -14), (16, -12), (0, 18))):
            cube = s3d.at(s3d.box(f"ice_cube_{i}", 24, 24, 24), x=cx, y=cy, z=12)
            cubes.append(s3d.material(cube, *SNOW))

    return s3d.assembly("mug_moscow_mule_copper", mug, handle, *cubes)
