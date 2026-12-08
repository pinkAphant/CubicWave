"""hole_punch_3hole_metal — 275x96x62 mm heavy-duty 3-hole desktop paper punch.

Painted-metal body (#32363E) with a chrome guide ruler, three punch heads, and a
hinged lever handle (s3d.joint('punch_lever_hinge', ...)).
"""
import sand3d as s3d

METAL = ("painted_metal", "#32363E")
CHROME = ("chrome", "#D4DAE0")
RUBBER = ("rubber", "#23262B")


def build():
    parts = []
    # body: 275 x 96 x 44 base slab with a recessed paper channel
    body = s3d.box("punch_body", 275, 96, 44)
    body = s3d.cut(body, s3d.at(s3d.box("paper_channel", 255, 30, 12), z=32))
    parts.append(s3d.material(body, *METAL))
    # chrome guide ruler along the front edge
    parts.append(s3d.at(s3d.material(s3d.box("guide_ruler", 255, 14, 10), *CHROME), y=-41, z=44))
    # three punch heads rising from the body top
    for i, x in enumerate((-80, 0, 80)):
        parts.append(s3d.at(s3d.material(s3d.box(f"punch_head_{i}", 26, 26, 18), *CHROME), x=x, y=10, z=44))
    # hinged lever handle: arm + rubber grip on a hinge pin at the rear
    with s3d.facets(8):
        pin = s3d.at(s3d.material(s3d.cylinder("lever_hinge_pin", 16, 60), *CHROME), x=-30, y=30, z=54, ry=90)
        arm = s3d.at(s3d.material(s3d.box("lever_arm", 16, 16, 16), *METAL), x=0, y=30, z=46)
        grip = s3d.at(s3d.material(s3d.cylinder("lever_grip", 24, 90), *RUBBER), x=8, y=30, z=54, ry=90)
    lever = s3d.group("punch_lever", pin, arm, grip)
    s3d.joint("punch_lever_hinge", lever, on=s3d.bbox(body, "+X+Z"), kind="revolute", axis="X", range=(0, 35))
    parts.append(lever)
    return s3d.assembly("hole_punch_3hole_metal", *parts)
