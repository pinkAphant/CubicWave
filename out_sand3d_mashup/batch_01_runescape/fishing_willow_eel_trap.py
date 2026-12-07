"""Draynor elongated willow eel trap with dual entry cones (920x360x360mm)."""
import sand3d as s3d

FRAME_MAT = ('oak', '#7D5934')
ROPE_MAT = ('fabric', '#BDA478')
ACCENT_MAT = ('rock', '#585B60')


def build():
    parts = []
    # Resting cradle skids at z=0
    for i, sx in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("cage_skid_%d" % i, 60, 320, 32), x=sx * 340, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    with s3d.facets(16):
        for i, hx in enumerate((-430, -154, 153, 430)):
            ring = s3d.at(s3d.torus("cage_ring_%d" % i, 330, 24), x=hx, z=212, ry=90)
            parts.append(s3d.material(ring, *FRAME_MAT))
        funnel = s3d.at(s3d.cone("entry_cone", 280, 200, 86), x=440, z=212, ry=-90)
        parts.append(s3d.material(funnel, *ROPE_MAT))
        for i, (sy, sz) in enumerate(((-160, 212), (160, 212), (0, 44), (0, 376))):
            slat = s3d.at(s3d.cylinder("cage_slat_%d" % i, 18, 920), x=-460, y=sy, z=sz, ry=90)
            parts.append(s3d.material(slat, *FRAME_MAT))
        buoy = s3d.at(s3d.sphere("float_buoy", 96), x=-400, z=384)
        parts.append(s3d.material(buoy, *ACCENT_MAT))
    return s3d.assembly("fishing_willow_eel_trap", *parts)
