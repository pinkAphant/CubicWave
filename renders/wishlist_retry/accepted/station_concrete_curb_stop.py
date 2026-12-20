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
    parts = []
    # trapezoid beam: full 1820 wide at the base, chamfered down to a 120 mm crest
    beam = s3d.at(s3d.box("curb_beam", W, D, H - 12), z=0)
    beam = s3d.chamfer(beam, 30, edges="all")
    beam = s3d.cut(beam, s3d.at(s3d.box("crest_tool", W + 40, 60, 40), z=H - 28))
    parts.append(s3d.material(beam, *CONCRETE))

    # twin safety stripes seated in the crest channel
    for i, sx in enumerate((-1, 1)):
        stripe = s3d.at(s3d.box(f"safety_stripe_{i}", 260, 120, 16), x=sx * 430, z=H - 24)
        parts.append(s3d.material(stripe, *YELLOW))

    # anchor pins through the beam ends
    with s3d.facets(8):
        for i, sx in enumerate((-1, 1)):
            pin = s3d.at(s3d.cylinder(f"anchor_pin_{i}", 24, 120), x=sx * 780, z=10)
            parts.append(s3d.material(pin, *STEEL))

    return s3d.assembly("station_concrete_curb_stop", *parts)
