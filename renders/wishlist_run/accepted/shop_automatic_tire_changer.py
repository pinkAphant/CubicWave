"""shop_automatic_tire_changer — 980x1180x1840 mm pneumatic shop tire-changer machine.

`painted_metal` (#c83428) cabinet base with side bead-breaker arm, rotating
`steel` (#383c42) turntable chuck, and rear duckhead tower (`s3d.facets(12)`).
"""
import sand3d as s3d

RED = ("painted_metal", "#c83428")
STEEL = ("steel", "#383c42")
CHROME = ("chrome", "#cfd6dd")
RUBBER = ("rubber", "#1d1f22")

W, D, H = 980, 1180, 1840


def build():
    parts = []
    # cabinet base with recessed front tool bay
    cab = s3d.box("changer_cabinet", W, 760, 860)
    cab = s3d.cut(cab, s3d.at(s3d.box("tool_bay_cut", 560, 220, 420), y=-300, z=180))
    parts.append(s3d.material(cab, *RED))
    # rotating turntable chuck on the cabinet top
    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("turntable_chuck", 420, 90), x=-120, y=-60, z=860), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("chuck_hub", 160, 120), x=-120, y=-60, z=950), *CHROME))
    # rear duckhead tower
    parts.append(s3d.material(
        s3d.at(s3d.box("duckhead_tower", 300, 300, 980), x=240, y=230, z=860), *RED))
    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("duckhead_neck", 120, 260), x=240, y=230, z=1580), *CHROME))
        parts.append(s3d.material(
            s3d.at(s3d.sphere("duckhead_ball", 200), x=240, y=230, z=1640), *STEEL))
    # side bead-breaker arm reaching over the turntable
    parts.append(s3d.material(
        s3d.at(s3d.box("bead_arm_post", 90, 90, 700), x=-440, y=-60, z=860), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("bead_arm_boom", 560, 70, 70), x=-200, y=-60, z=1490), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("bead_tool", 60, 60, 160), x=40, y=-60, z=1340), *CHROME))
    # air hose from tower down to the floor
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("air_hose", 40, 860), x=430, y=230, z=0), *RUBBER))
    return s3d.assembly("shop_automatic_tire_changer", *parts)
