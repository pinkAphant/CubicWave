"""C12 3000x6000x1950 mm Euro-gap flanked by concrete hubba ledge and rail."""
import sand3d as s3d

CONCRETE = ("concrete", "#D6D2C6")
STEEL = ("brushed_steel", "#B5BCC4")
RAIL_RED = ("painted_metal", "#D93829")


def build():
    # Base slab (3000 x 6000 x 200 at z=0)
    base_slab = s3d.at(
        s3d.material(s3d.box("eurogap_base_slab", 3000, 6000, 200), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )

    # Takeoff bank (200 -> 900 mm): for ry=90, poly points are (-Z_local, Y)
    bank_pts = [
        (0, -2800),
        (0, -600),
        (-700, -600),
    ]
    takeoff_bank = s3d.at(
        s3d.material(s3d.extrude("takeoff_bank", s3d.poly(bank_pts), 2100), *CONCRETE),
        x=-1050,
        y=0,
        z=200,
        ry=90,
    )

    # Upper landing deck (z=200..1500, y=+400..+3000)
    upper_deck = s3d.at(
        s3d.material(s3d.box("upper_landing_deck", 3000, 2600, 1300), *CONCRETE),
        x=0,
        y=1700,
        z=200,
    )

    # Left (-X) sloped concrete hubba ledge capped in brushed_steel (top z=1950)
    hubba_pts = [
        (-700, -600),
        (-1300, 400),
        (-1300, 2996),
        (-1726, 2996),
        (-1726, 400),
        (-1126, -600),
    ]
    hubba_ledge = s3d.at(
        s3d.material(s3d.extrude("concrete_hubba_ledge", s3d.poly(hubba_pts), 446), *CONCRETE),
        x=-1496,
        y=0,
        z=200,
        ry=90,
    )
    hubba_coping_slope = s3d.at(
        s3d.material(s3d.box("hubba_steel_coping", 442, 1170, 24), *STEEL),
        x=-1273,
        y=-100,
        z=1620,
        rx=31,
    )
    hubba_coping_top = s3d.at(
        s3d.material(s3d.box("hubba_steel_coping_top", 442, 2596, 24), *STEEL),
        x=-1273,
        y=1698,
        z=1926,
    )

    # Right (+X) sloped 60 mm square painted_metal red grind rail rising to z=1950
    rail_post_front = s3d.at(
        s3d.material(s3d.box("rail_post_front", 44, 44, 440), *RAIL_RED),
        x=1275,
        y=-550,
        z=880,
    )
    rail_post_mid = s3d.at(
        s3d.material(s3d.box("rail_post_mid", 44, 44, 440), *RAIL_RED),
        x=1275,
        y=450,
        z=1490,
    )
    rail_post_rear = s3d.at(
        s3d.material(s3d.box("rail_post_rear", 44, 44, 440), *RAIL_RED),
        x=1275,
        y=2850,
        z=1490,
    )
    rail_slope = s3d.at(
        s3d.material(s3d.box("grind_rail_slope", 52, 1180, 60), *RAIL_RED),
        x=1275,
        y=-50,
        z=1590,
        rx=31,
    )
    rail_top = s3d.at(
        s3d.material(s3d.box("grind_rail_top", 60, 2460, 60), *RAIL_RED),
        x=1275,
        y=1660,
        z=1890,
    )

    return s3d.assembly(
        "c12_skate_eurogap_rail_3x6",
        base_slab,
        takeoff_bank,
        upper_deck,
        hubba_ledge,
        hubba_coping_slope,
        hubba_coping_top,
        rail_post_front,
        rail_post_mid,
        rail_post_rear,
        rail_slope,
        rail_top,
    )
