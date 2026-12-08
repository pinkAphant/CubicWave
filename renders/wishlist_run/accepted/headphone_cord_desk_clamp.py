"""Spring-C desk-edge headphone and cable hanger clamp."""
import sand3d as s3d

METAL = ("painted_metal", "#2C3036")
RUBBER = ("rubber", "#444850")


def build():
    # C-clamp body (48 x 72 x 68)
    top_jaw = s3d.at(s3d.material(s3d.box("clamp_top_jaw", 48, 72, 12), *METAL), z=56)
    spine = s3d.at(s3d.material(s3d.box("clamp_spine", 48, 14, 68), *METAL), y=29, z=0)
    bot_jaw = s3d.at(s3d.material(s3d.box("clamp_bot_jaw", 48, 58, 12), *METAL), y=-7, z=0)

    # Rubber padded jaw + twin front cable notches
    pad = s3d.at(s3d.material(s3d.box("rubber_jaw_pad", 40, 48, 10), *RUBBER), y=-8, z=12)
    notch_l = s3d.at(s3d.material(s3d.box("cable_notch_l", 10, 16, 16), *METAL), x=-14, y=-30, z=54)
    notch_r = s3d.at(s3d.material(s3d.box("cable_notch_r", 10, 16, 16), *METAL), x=14, y=-30, z=54)

    return s3d.assembly(
        "headphone_cord_desk_clamp",
        top_jaw,
        spine,
        bot_jaw,
        pad,
        notch_l,
        notch_r,
    )
