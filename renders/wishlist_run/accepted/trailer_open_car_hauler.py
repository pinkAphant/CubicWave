"""Tandem-axle open car-hauler trailer with fold-down rear ramps."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
RUST = ("steel", "#6E3F26")
TIRE = ("rubber", "#1C1E22")
RIM = ("aluminium", "#9AA0A6")
CHROME = ("chrome", "#D4DAE0")

BED_W = 2200
BED_L = 5200
DECK_Z = 420


def build():
    parts = []
    # Main channel frame rails seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_rail_{sx}", 90, BED_L, 120), *STEEL), x=sx * 1020, z=300))
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{sx}", 260, BED_L, 24), *RUST), x=sx * 820, z=420))

    # Deck crossmembers
    for cy in range(-2400, 2401, 800):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{cy}", BED_W, 60, 60), *STEEL), y=cy, z=360))

    # Front A-frame tongue + winch post
    parts.append(s3d.at(s3d.material(s3d.box("tongue_l", 70, 1400, 70), *STEEL), x=-320, y=-3200, z=300, rz=-22))
    parts.append(s3d.at(s3d.material(s3d.box("tongue_r", 70, 1400, 70), *STEEL), x=320, y=-3200, z=300, rz=22))
    parts.append(s3d.at(s3d.material(s3d.box("winch_post", 140, 140, 420), *STEEL), y=-2680, z=300))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("winch_drum", 160, 220), *CHROME), x=-110, y=-2680, z=620, ry=90))

    # Twin tandem axle wheels
    with s3d.facets(12):
        for sx in (-1, 1):
            for wy in (-420, 420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{wy}", 680, 240), *TIRE), x=sx * 1140 - 120, y=wy, z=340, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_{sx}_{wy}", 380, 260), *RIM), x=sx * 1140 - 130, y=wy, z=340, ry=90))

    # Twin fenders
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"fender_{sx}", 280, 1800, 30), *RUST), x=sx * 1000, y=0, z=680))

    # Fold-down rear loading ramps hinged at rear edge
    ramp_l = s3d.at(s3d.material(s3d.box("ramp_l", 220, 1200, 24), *RUST), x=-760, y=3180, z=400)
    ramp_r = s3d.at(s3d.material(s3d.box("ramp_r", 220, 1200, 24), *RUST), x=760, y=3180, z=400)
    ramp_grp = s3d.group("ramp_group", ramp_l, ramp_r)
    parts.append(s3d.joint("ramp_hinge", ramp_grp, on=s3d.bbox(parts[1], "+Y+Z"), kind="revolute", axis="X", range=(0, 75)))

    return s3d.assembly("trailer_open_car_hauler", *parts)
