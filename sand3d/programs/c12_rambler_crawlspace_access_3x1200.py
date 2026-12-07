"""C12 3000x250x1200 mm crawlspace access stem wall seated at z=0."""
import sand3d as s3d
from c12_rambler_common import box

CONCRETE = ("concrete", "#8d8c87")
STEEL = ("steel", "#7e848a")
PAINTED_METAL = ("painted_metal", "#384858")
CHROME = ("chrome", "#e6e8ea")


def build():
    w, d, h = 3000, 250, 1200
    ow, oh = 880, 680
    ob = 160
    ot = ob + oh
    side = (w - ow) // 2
    parts = [
        box("left_pier", side, d, h, CONCRETE, x=-(ow + side) // 2),
        box("right_pier", side, d, h, CONCRETE, x=(ow + side) // 2),
        box("threshold_curb", ow, d, ob, CONCRETE, x=0, z=0),
        box("lintel", ow, d, h - ot, CONCRETE, x=0, z=ot),
    ]
    # Steel jamb frame inset cleanly inside the 880x680 masonry opening
    jt, jd = 36, 190
    left_jamb = box("left_jamb", jt, jd, oh, STEEL, x=-(ow // 2 - jt // 2), y=-10, z=ob)
    right_jamb = box("right_jamb", jt, jd, oh, STEEL, x=(ow // 2 - jt // 2), y=-10, z=ob)
    head_jamb = box("head_jamb", ow - 2 * jt, jd, jt, STEEL, x=0, y=-10, z=ot - jt)
    parts += [left_jamb, right_jamb, head_jamb]

    # Hinged insulated steel access hatch leaf (clear opening 808 x 644)
    dw, dh = 796, 632
    door = box("door_panel", dw, 36, dh, PAINTED_METAL, x=0, y=-46, z=ob + 6)
    latch = box("turn_latch", 52, 22, 28, CHROME, x=310, y=-75, z=ob + 320)
    leaf = s3d.group("crawlspace_hatch_leaf", door, latch)
    s3d.joint(
        "crawlspace_hatch_hinge",
        leaf,
        on=s3d.bbox(left_jamb, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 110),
    )
    parts.append(leaf)
    return s3d.assembly("c12_rambler_crawlspace_access_3x1200", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_crawlspace_access_3x1200.glb")
