"""Classic heavy-iron Lincoln-style stick arc-welder transformer box."""
import sand3d as s3d

RED = ("painted_metal", "#B32B24")
RUBBER = ("rubber", "#222426")
BRASS = ("brass", "#D4A446")
STEEL = ("steel", "#363A40")


def build():
    parts = []
    # 440 x 560 x 640 mm tombstone-curved red steel housing
    parts.append(s3d.at(s3d.material(s3d.box("welder_body", 440, 560, 520), *RED), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tombstone_top", 440, 120), *RED), z=520))
        # Top amperage crank wheel
        parts.append(s3d.at(s3d.material(s3d.cylinder("amperage_crank", 140, 44), *STEEL), z=600))
        parts.append(s3d.at(s3d.material(s3d.box("crank_handle", 24, 24, 40), *BRASS), x=50, z=590))
        # Front meter dial & stinger leads
        parts.append(s3d.at(s3d.material(s3d.cylinder("amp_meter", 110, 24), *BRASS), y=-280, z=380, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("stinger_lead", 24, 24, 340), *RUBBER), x=230, y=-120, z=120))
        parts.append(s3d.at(s3d.material(s3d.box("ground_clamp", 44, 80, 44), *STEEL), x=230, y=120, z=120))
    asm = s3d.assembly("welding_stick_arc_box", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
