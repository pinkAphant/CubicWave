"""Portable 5-gallon pneumatic tire bead-seater blaster tank seated at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A624")
BRASS = ("brass", "#C49A42")
STEEL = ("steel", "#383C40")
BLACK = ("rubber", "#1E2024")


def build():
    parts = []
    # Skid base frame (480 x 340 x 24)
    skid = s3d.at(s3d.material(s3d.box("blaster_skid", 480, 340, 24), *STEEL), z=0)
    parts.append(skid)

    # Horizontal 5-gallon air cylinder (d=240, len=420) along X at z=240
    with s3d.facets(16):
        tank = s3d.at(
            s3d.material(s3d.cylinder("blaster_tank", 240, 420), *GOLD),
            x=-210,
            y=0,
            z=240,
            ry=90,
        )
        # End caps
        cap_l = s3d.at(
            s3d.material(s3d.cylinder("blaster_cap_l", 252, 24), *STEEL),
            x=-230,
            y=0,
            z=240,
            ry=90,
        )
        cap_r = s3d.at(
            s3d.material(s3d.cylinder("blaster_cap_r", 252, 24), *STEEL),
            x=206,
            y=0,
            z=240,
            ry=90,
        )
        parts.extend([tank, cap_l, cap_r])

    # Two cradle saddles connecting skid to tank
    for cx in (-140, 140):
        saddle = s3d.at(s3d.material(s3d.box(f"cradle_{cx}", 36, 220, 140), *STEEL), x=cx, y=0, z=24)
        parts.append(saddle)

    # Brass quick-dump ball valve + flared steel duckbill nozzle on front (-Y)
    with s3d.facets(12):
        valve_body = s3d.at(
            s3d.material(s3d.cylinder("blaster_valve", 48, 90), *BRASS),
            x=210,
            y=-40,
            z=240,
            rx=90,
        )
        valve_lever = s3d.at(s3d.material(s3d.box("blaster_lever", 16, 90, 16), *BRASS), x=210, y=-110, z=260)
        nozzle = s3d.at(
            s3d.material(s3d.cone("blaster_duckbill", 44, 130, d2=76), *STEEL),
            x=210,
            y=-120,
            z=240,
            rx=90,
        )
        parts.extend([valve_body, valve_lever, nozzle])

    return s3d.assembly("welding_tire_bead_blaster", *parts)
