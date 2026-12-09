"""Reinforced scrap-steel firing-slit wall with sliding shutter."""
import sand3d as s3d

STEEL = ("steel", "#4A443F")
SHUTTER = ("painted_metal", "#643B28")

W, T, H = 2000, 320, 2400
SLIT_W, SLIT_H, SLIT_Z = 900, 180, 1350


def build():
    parts = []
    # Lower heavy steel plate (z=0..1350)
    lower = s3d.at(s3d.material(s3d.box("wall_lower_plate", W, T, SLIT_Z), *STEEL), z=0)
    parts.append(lower)

    # Upper lintel plate (z=1530..2400)
    upper = s3d.at(s3d.material(s3d.box("wall_upper_lintel", W, T, H - (SLIT_Z + SLIT_H)), *STEEL), z=SLIT_Z + SLIT_H)
    parts.append(upper)

    # Side piers framing the 900 mm embrasure
    pier_w = (W - SLIT_W) // 2
    pier_l = s3d.at(s3d.material(s3d.box("pier_left", pier_w, T, SLIT_H), *STEEL), x=-(SLIT_W + pier_w) // 2, z=SLIT_Z)
    pier_r = s3d.at(s3d.material(s3d.box("pier_right", pier_w, T, SLIT_H), *STEEL), x=(SLIT_W + pier_w) // 2, z=SLIT_Z)
    parts.extend([pier_l, pier_r])

    # Sliding steel shutter on prismatic joint
    shutter = s3d.at(s3d.material(s3d.box("slit_shutter", SLIT_W + 40, 24, SLIT_H + 40), *SHUTTER), y=-148, z=SLIT_Z - 20)
    s3d.joint(
        "slit_shutter_slide",
        shutter,
        on=s3d.bbox(pier_r, "-Y-Z"),
        kind="prismatic",
        axis="X",
        range=(0, 450),
    )
    parts.append(shutter)

    return s3d.assembly("scrap_fort_gun_slit_wall", *parts)
