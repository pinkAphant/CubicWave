import sand3d as s3d

ALUMINUM = ("brushed_steel", "#8C949E")
FABRIC = ("fabric", "#383C44")
DARK = ("plastic", "#20242A")

LENGTH = 118
WIDTH = 34
HEIGHT = 14


def build():
    profile = s3d.rect(102, 34, chamfer=3)
    bar = s3d.at(s3d.material(s3d.extrude("chamfered_aluminum_hub", profile, 14), *ALUMINUM), x=8, z=0)
    cutters = []
    for name, x, w, h in (("hdmi", -25, 16, 6), ("usb_a_1", 0, 15, 6), ("usb_a_2", 21, 15, 6), ("sd_card", 42, 13, 3)):
        cutters.append(s3d.at(s3d.box(f"{name}_cavity_tool", w, 10, h), x=x, y=-15, z=4))
    bar = s3d.cut(bar, *cutters)
    s3d.material(bar, *ALUMINUM)
    pigtail = s3d.material(s3d.wire("braided_usb_c_pigtail", [(-43, 0, 7), (-52, 0, 7), (-55, 5, 7)], 10), *FABRIC)
    tip = s3d.at(s3d.material(s3d.box("usb_c_pigtail_tip", 10, 10, 10), *DARK), x=-54, y=5, z=2)
    return s3d.assembly("usb_c_hub_7in1_bar", bar, pigtail, tip)
