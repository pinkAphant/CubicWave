"""Vintage spinning spring seed-packet display rack stocked with colorful packets."""
import sand3d as s3d

GREEN = ("painted_metal", "#3E6E44")
YELLOW = ("plastic", "#F4E268")
PINK = ("plastic", "#F488AC")


def build():
    parts = []
    with s3d.facets(8):
        # Cast-iron tripod base seated at z=0
        for i, (lx, ly) in enumerate(((0, -180), (-156, 90), (156, 90))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_foot_{i}", 48, 24), *GREEN), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub", 120, 48), *GREEN), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_post", 36, 1348), *GREEN), z=72))

    # Rotating wire tower with 4 tiers of seed packets
    with s3d.facets(6):
        for i, tz in enumerate((260, 560, 860, 1160)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wire_ring_{i}", 420, 16), *GREEN), z=tz))
            for j in range(4):
                import math
                ang = j * 90
                rad = 180
                px = int(round(rad * math.cos(math.radians(ang))))
                py = int(round(rad * math.sin(math.radians(ang))))
                mat = YELLOW if (i + j) % 2 == 0 else PINK
                parts.append(s3d.at(s3d.material(s3d.box(f"packet_{i}_{j}", 72, 16, 110), *mat), x=px, y=py, z=tz + 16))

    # Top finial
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_ball", 64), *GREEN), z=1356))

    rack_group = s3d.group("rack_spin_group", *parts[4:])
    rack_joint = s3d.joint("rack_spin", rack_group, on=s3d.bbox(parts[3], "+Z"), kind="revolute", axis="Z", range=(0, 360))

    return s3d.assembly("sd_spring_gazing_decor_seed_packet_display_rack", *parts[:4], rack_joint)
