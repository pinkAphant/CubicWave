"""Twin-compartment blue/green street recycling & trash bin corral (1540x740x1080mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#0077B6")
LID = ("plastic", "#2D6A4F")
ACC = ("painted_metal", "#F4F6F8")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Twin-compartment street recycling and trash station
    parts.append(s3d.material(s3d.box("base_frame_1", 1540, 740, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("bin_l_2", 700, 680, 880), *BODY), x=-380, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("bin_r_3", 700, 680, 880), *LID), x=380, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap_4", 1560, 760, 110), *ACC), z=960))
    return s3d.assembly("dumpster_bin_recycling_twin", *parts)
