"""Wasteland mailbox welded onto a scrap car steel rim and bent exhaust-pipe post (420x520x1260 mm)."""
import sand3d as s3d

RIM_RUST = ("steel", "#6E4026")
PIPE = ("steel", "#5C6066")
BOX_YEL = ("painted_metal", "#C6982E")


def build():
    parts = []
    with s3d.facets(20):
        parts.append(s3d.material(s3d.tube("base_rim", 410, 360, 165), *RIM_RUST))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rim_dish", 365, 24), *RIM_RUST), z=75))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_pipe", 58, 960), *PIPE), z=95))
        parts.append(s3d.at(s3d.material(s3d.cylinder("box_top", 200, 490), *BOX_YEL), y=245, z=1160, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("box_bot", 200, 490, 110), *BOX_YEL), z=1055))
    asm = s3d.assembly("roadside_mailbox_wheel_rim_stand", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
