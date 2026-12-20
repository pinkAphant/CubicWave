"""Four-post country-club golf cart with leather bench, roof, and rear bag rack."""
import sand3d as s3d

CREAM = ("plastic", "#EAE8DC")
LEATHER = ("leather", "#D8CEB8")
STEEL = ("steel", "#2A2E34")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D0D6DC")

WHEEL_D = 340
CHASSIS_Z = 120


def _wheel(name, x, y):
    with s3d.facets(12):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, 120), *RUBBER), x=x - 60, y=y, z=WHEEL_D // 2, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 170, 136), *CHROME), x=x - 68, y=y, z=WHEEL_D // 2, ry=90)
    return s3d.group(name, tire, hub)


def build():
    parts = []
    # Four turf tires seated at z=0
    for i, (x, y) in enumerate([(-490, -680), (490, -680), (-490, 680), (490, 680)]):
        parts.append(_wheel(f"wheel_{i}", x, y))

    # Cream plastic chassis tub (1220 x 2380 x 120 at z=120)
    chassis = s3d.at(s3d.material(s3d.box("chassis_tub", 1220, 2380, 120), *CREAM), x=0, y=0, z=CHASSIS_Z)
    parts.append(chassis)

    # Leather bench seat (960 x 420 x 120 at z=240)
    seat_base = s3d.at(s3d.material(s3d.box("leather_bench_seat", 960, 420, 120), *LEATHER), x=0, y=180, z=240)
    seat_back = s3d.at(s3d.material(s3d.box("leather_bench_back", 960, 110, 420), *LEATHER), x=0, y=360, z=360)
    parts.extend([seat_base, seat_back])

    # Rear golf-bag rack (960 x 260 x 120 at z=240)
    rack = s3d.at(s3d.material(s3d.box("golf_bag_rack", 960, 260, 120), *STEEL), x=0, y=920, z=240)
    parts.append(rack)

    # Four-post canopy roof (1220 x 2380 x 120 at z=1660)
    for i, (x, y) in enumerate([(-540, -680), (540, -680), (-540, 680), (540, 680)]):
        strut = s3d.at(s3d.material(s3d.box(f"canopy_strut_{i}", 60, 60, 1420), *STEEL), x=x, y=y, z=240)
        parts.append(strut)
    roof = s3d.at(s3d.material(s3d.box("canopy_roof", 1220, 2380, 120), *CREAM), x=0, y=0, z=1660)
    parts.append(roof)

    # Steering column + revolute steering wheel
    col = s3d.at(s3d.material(s3d.box("steering_column", 60, 60, 420), *STEEL), x=-320, y=-320, z=240)
    with s3d.facets(12):
        rim = s3d.at(s3d.material(s3d.torus("steering_wheel_rim", 260, 30), *RUBBER), x=-320, y=-320, z=660)
    spoke = s3d.at(s3d.material(s3d.box("steering_wheel_spoke", 220, 24, 24), *CHROME), x=-320, y=-320, z=648)
    wheel_grp = s3d.group("steering_wheel_group", rim, spoke)
    parts.append(col)
    parts.append(s3d.joint("steer_wheel", wheel_grp, on=s3d.bbox(col, "+Z"), kind="revolute", axis="Z", range=(-90, 90)))

    return s3d.assembly("kart_country_club_golf_cart", *parts)
