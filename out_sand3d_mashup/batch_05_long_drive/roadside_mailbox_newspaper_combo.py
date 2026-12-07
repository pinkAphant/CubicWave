"""Rural mailbox on wooden post with a yellow cylindrical roadside newspaper tube underneath (240x520x1290 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
BOX_GRN = ("painted_metal", "#3B5E48")
TUBE_YEL = ("plastic", "#D4A62A")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("post", 96, 96, 1070), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("mb_base", 205, 500, 115), *BOX_GRN), z=1070))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mb_arch", 205, 500), *BOX_GRN), y=250, z=1180, rx=90))
        # Open-front yellow newspaper tube mounted below box
        parts.append(s3d.at(s3d.material(s3d.tube("news_tube", 155, 138, 430), *TUBE_YEL), x=125, y=215, z=910, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("tube_bracket", 145, 42, 24), *PINE), x=65, z=840))
    asm = s3d.assembly("roadside_mailbox_newspaper_combo", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
