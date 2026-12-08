"""Four-post golf cart with leather bench, golf-bag rack, and canopy."""
import sand3d as s3d

CREAM = ("plastic", "#EAE8DC")
LEATHER = ("leather", "#D8CEB8")
STEEL = ("steel", "#2A2E34")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D0D6DC")

WHEEL_D = 340
WHEEL_W = 110


def build():
    parts = []
    # Four turf tires seated at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", WHEEL_D, WHEEL_W), *RUBBER),
                    x=sx * 505, y=sy * 720, z=170, ry=90,
                )
                parts.append(tire)

    # Cream plastic chassis body (1020 x 2200 x 220)
    chassis = s3d.at(s3d.material(s3d.box("chassis_body", 1020, 2200, 220), *CREAM), z=180)
    parts.append(chassis)

    # Leather bench seat (920 x 420 x 120)
    seat_base = s3d.at(s3d.material(s3d.box("bench_seat", 920, 420, 120), *LEATHER), y=-180, z=400)
    seat_back = s3d.at(s3d.material(s3d.box("bench_back", 920, 100, 420), *LEATHER), y=20, z=520)
    parts.extend([seat_base, seat_back])

    # Rear golf-bag rack (960 x 260 x 120)
    rack = s3d.at(s3d.material(s3d.box("golf_bag_rack", 960, 260, 120), *STEEL), y=980, z=400)
    parts.append(rack)

    # Four-post canopy roof (1220 x 2380 x 120) on steel struts
    roof = s3d.at(s3d.material(s3d.box("canopy_roof", 1220, 2380, 120), *CREAM), z=1660)
    parts.append(roof)
    for sx in (-1, 1):
        for sy in (-1, 1):
            strut = s3d.at(s3d.material(s3d.box(f"canopy_strut_{sx}_{sy}", 48, 48, 1260), *STEEL), x=sx * 480, y=sy * 920, z=400)
            parts.append(strut)

    # Steering column + wheel on revolute joint
    with s3d.facets(12):
        column = s3d.at(s3d.material(s3d.cylinder("steer_column", 48, 320), *STEEL), y=-420, z=400, rx=-25)
        rim = s3d.at(s3d.material(s3d.torus("steer_rim", 260, 32), *CHROME), y=-520, z=720, rx=65)
    hub = s3d.at(s3d.material(s3d.box("steer_hub", 80, 80, 40), *CHROME), y=-520, z=700)
    steer_group = s3d.group("steer_group", column, rim, hub)
    parts.append(s3d.joint("steer_wheel", steer_group, on=s3d.bbox(chassis, "+Z"), kind="revolute", axis="Z", range=(-45, 45)))

    return s3d.assembly("kart_country_club_golf_cart", *parts)
