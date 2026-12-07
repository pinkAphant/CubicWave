"""Barbarian Village split-willow river weir basket (840x480x480mm)."""
import sand3d as s3d

FRAME_MAT = ('bark', '#6B4E32')
ROPE_MAT = ('pine', '#9E7848')
ACCENT_MAT = ('rock', '#65686E')


def build():
    parts = []
    # Resting cradle skids at z=0
    for i, sx in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("cage_skid_%d" % i, 60, 440, 32), x=sx * 300, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    with s3d.facets(16):
        for i, hx in enumerate((-390, -140, 140, 390)):
            ring = s3d.at(s3d.torus("cage_ring_%d" % i, 450, 24), x=hx, z=272, ry=90)
            parts.append(s3d.material(ring, *FRAME_MAT))
        funnel = s3d.at(s3d.cone("entry_cone", 400, 200, 86), x=400, z=272, ry=-90)
        parts.append(s3d.material(funnel, *ROPE_MAT))
        for i, (sy, sz) in enumerate(((-220, 272), (220, 272), (0, 44), (0, 496))):
            slat = s3d.at(s3d.cylinder("cage_slat_%d" % i, 18, 840), x=-420, y=sy, z=sz, ry=90)
            parts.append(s3d.material(slat, *FRAME_MAT))
        buoy = s3d.at(s3d.sphere("float_buoy", 96), x=-360, z=504)
        parts.append(s3d.material(buoy, *ACCENT_MAT))
    return s3d.assembly("fishing_barbarian_weir", *parts)
