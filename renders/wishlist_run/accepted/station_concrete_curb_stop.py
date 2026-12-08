"""station_concrete_curb_stop — 1820x180x140 mm precast concrete parking wheel-stop block.

Chamfered `concrete` (#888a84) trapezoid beam seated at z=0 with twin `painted_metal`
(#e4b424) safety stripes and anchor pins (`s3d.facets(8)`).
"""
import sand3d as s3d

CONCRETE = ("concrete", "#888a84")
YELLOW = ("painted_metal", "#e4b424")
STEEL = ("steel", "#a8abb0")

W, D, H = 1820, 180, 140


def build():
    beam = s3d.at(s3d.material(s3d.box("curb_beam", W, D, H), *CONCRETE), z=0)
    beam = s3d.chamfer(beam, 20, edges="all")

    stripes = []
    for i, sx in enumerate((-600, 0, 600)):
        stripes.append(s3d.at(s3d.material(s3d.box(f"safety_stripe_{i}", 220, D + 8, 16), *YELLOW),
                              x=sx, z=H - 16))

    pins = []
    with s3d.facets(8):
        for i, px in enumerate((-760, 760)):
            pins.append(s3d.at(s3d.material(s3d.cylinder(f"anchor_pin_{i}", 24, 20), *STEEL),
                               x=px, z=H - 20))

    return s3d.assembly("station_concrete_curb_stop", beam, *stripes, *pins)
