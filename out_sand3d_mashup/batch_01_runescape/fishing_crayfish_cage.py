"""Lumbridge small cylindrical crayfish cage with twine hoops (580x380x380mm)."""
import sand3d as s3d

FRAME_MAT = ('pine', '#A67E4C')
ROPE_MAT = ('fabric', '#B89E74')
ACCENT_MAT = ('steel', '#454A52')


def build():
    parts = []
    # Resting cradle skids at z=0
    for i, sx in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("cage_skid_%d" % i, 60, 340, 32), x=sx * 170, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    with s3d.facets(16):
        for i, hx in enumerate((-260, -97, 96, 260)):
            ring = s3d.at(s3d.torus("cage_ring_%d" % i, 350, 24), x=hx, z=222, ry=90)
            parts.append(s3d.material(ring, *FRAME_MAT))
        funnel = s3d.at(s3d.cone("entry_cone", 300, 200, 86), x=270, z=222, ry=-90)
        parts.append(s3d.material(funnel, *ROPE_MAT))
        for i, (sy, sz) in enumerate(((-170, 222), (170, 222), (0, 44), (0, 396))):
            slat = s3d.at(s3d.cylinder("cage_slat_%d" % i, 18, 580), x=-290, y=sy, z=sz, ry=90)
            parts.append(s3d.material(slat, *FRAME_MAT))
        buoy = s3d.at(s3d.sphere("float_buoy", 96), x=-230, z=404)
        parts.append(s3d.material(buoy, *ACCENT_MAT))
    return s3d.assembly("fishing_crayfish_cage", *parts)
