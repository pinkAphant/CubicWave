"""Truss-clamp steel lighting bar with four aimed par cans."""
import sand3d as s3d

STEEL = ("steel", "#34383E")
CAN_DARK = ("painted_metal", "#22252A")
MAGENTA = ("light", "#FF44CC")
CYAN = ("light", "#48E8FF")


def build():
    parts = []
    # Truss-clamp mounting bracket seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("clamp_foot", 120, 180, 24), *STEEL), x=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_upright", 48, 48, 120), *STEEL), x=-420, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_arm", 120, 48, 36), *STEEL), x=-380, z=104))
    # Main horizontal steel lighting bar (960 x 48 x 48 at z=100..148)
    parts.append(s3d.at(s3d.material(s3d.box("lighting_bar", 960, 48, 48), *STEEL), x=0, z=100))

    # Four aimed par cans glowing magenta and cyan
    with s3d.facets(8):
        for i, cx in enumerate((-330, -110, 110, 330)):
            mat = MAGENTA if i % 2 == 0 else CYAN
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"par_can_{i}", 110, 110), *CAN_DARK), x=cx, z=100))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"par_lens_{i}", 96, 16), *mat), x=cx, z=88))

    return s3d.assembly("club_led_wash_bar_4head", *parts)
