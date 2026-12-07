"""mon_art_steel_ribbon_torus — 3600x2800x4200 mm crimson split-torus civic sculpture.

Faceted crimson split torus tilted 62 deg, sunk into a chamfered dark concrete
triangular plaza plinth, pierced by a tilted brushed-steel square beam needle.
"""
import sand3d as s3d

CRIMSON = ("painted_metal", "#b81f2d")
CONCRETE = ("concrete", "#3c3f45")
STEEL = ("brushed_steel", "#a8b0b8")


def build():
    # low chamfered triangular dark concrete plinth 3600x2800x420
    tri = s3d.poly([(-1800, -1400), (1800, -1400), (0, 1421)])
    plinth = s3d.extrude("triangular_plinth", tri, 420)
    plinth = s3d.chamfer(plinth, 40, edges="side")
    plinth = s3d.material(plinth, *CONCRETE)

    # crimson faceted split torus, tilted 62 deg, bottom sunk into the plinth
    with s3d.facets(12):
        ring = s3d.torus("split_torus", 3080, 520)
    gap = s3d.at(s3d.box("torus_split_cut", 700, 900, 900), x=0, y=1620, z=0)
    ring = s3d.cut(ring, gap)
    ring = s3d.at(ring, x=0, y=-200, z=1920, rx=62)
    ring = s3d.material(ring, *CRIMSON)

    # tilted brushed-steel square beam needle piercing the ring's lower band
    needle = s3d.box("steel_needle", 240, 240, 3910)
    needle = s3d.at(needle, x=250, y=-900, z=300, ry=-6, rx=4)
    needle = s3d.material(needle, *STEEL)

    return s3d.assembly("mon_art_steel_ribbon_torus", plinth, ring, needle)
