"""Wall-mounted brass hand-towel ring 180x75x220mm, wall back +Y, front -Y."""
import sand3d as s3d

BRASS = ("brass", "#CCA03D")


def build():
    with s3d.facets(10):
        rosette = s3d.at(s3d.material(s3d.cylinder(
            "brass_rosette", 64, 18), *BRASS), y=36, z=183, rx=90)
        rosette_step = s3d.at(s3d.material(s3d.cylinder(
            "rosette_step", 44, 12), *BRASS), y=24, z=183, rx=90)
    with s3d.facets(6):
        arm = s3d.material(s3d.wire(
            "knuckle_arm", [(0, 18, 183), (0, -41, 183)], 22), *BRASS)
        peg = s3d.material(s3d.wire(
            "ring_peg", [(0, -25, 198), (0, -25, 145)], 12), *BRASS)
    with s3d.facets(8):
        knuckle = s3d.at(s3d.material(s3d.cylinder(
            "knuckle", 28, 24), *BRASS), y=-13, z=183, rx=90)
        ring = s3d.at(s3d.material(s3d.torus(
            "towel_ring", 164, 16), *BRASS), y=-25, z=83, rx=90)
    return s3d.assembly("towel_ring_brass_hand", rosette, rosette_step,
                        arm, peg, knuckle, ring)
