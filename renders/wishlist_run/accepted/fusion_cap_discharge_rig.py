"""Wheeled high-voltage capacitor discharge test cart with pulse caps and spark-gap probe arm."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
RUBBER = ("rubber", "#222426")
CAP_BLUE = ("painted_metal", "#2E5A88")
COPPER = ("copper", "#C67B48")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # 4 rubber tires at z=0 (d=140, centers at z=70)
    with s3d.facets(10):
        for sx in (-320, 320):
            for sy in (-420, 420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", 140, 60), *RUBBER), x=sx, y=sy, z=70, rx=90))

    # Steel chassis frame at z=120..180
    parts.append(s3d.at(s3d.material(s3d.box("chassis_deck", 740, 960, 60), *STEEL), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("frame_post_l", 40, 40, 880), *STEEL), x=-330, y=380, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_post_r", 40, 40, 880), *STEEL), x=330, y=380, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top_bar", 700, 40, 40), *STEEL), y=380, z=1020))

    # Bank of 4 blue pulse capacitors (d=140, h=420)
    with s3d.facets(12):
        for cx in (-210, -70, 70, 210):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pulse_cap_{cx}", 120, 420), *CAP_BLUE), x=cx, y=120, z=180))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_brass_top_{cx}", 128, 24), *BRASS), x=cx, y=120, z=600))

    # Articulated copper spark-gap probe arm reaching z=1180
    parts.append(s3d.at(s3d.material(s3d.box("probe_pedestal", 80, 80, 240), *STEEL), x=0, y=-240, z=180))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("probe_arm_lower", 36, 480), *COPPER), x=0, y=-240, z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("probe_arm_upper", 28, 320), *COPPER), x=0, y=-240, z=860))
        parts.append(s3d.at(s3d.material(s3d.sphere("spark_gap_ball", 60), *BRASS), x=0, y=-240, z=1120))

    return s3d.assembly("fusion_cap_discharge_rig", *parts)
