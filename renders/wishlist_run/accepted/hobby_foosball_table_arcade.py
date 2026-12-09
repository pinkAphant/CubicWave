"""Full-size wood-grain arcade foosball soccer table with 8 chrome rods."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
STEEL = ("steel", "#23262C")
GRASS = ("grass", "#2E8B4E")
WHITE = ("painted_metal", "#F4F6F8")
CHROME = ("chrome", "#D8DEE6")
RED = ("painted_metal", "#D42626")
BLUE = ("painted_metal", "#2658C8")

W, D, H = 1420, 760, 880


def build():
    parts = []
    # 4 steel legs (z=0..620)
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.material(s3d.cylinder(f"steel_leg_{sx}_{sy}", 56, 620), *STEEL),
                    x=sx * 620,
                    y=sy * 300,
                    z=0,
                )
                parts.append(leg)

    # Oak cabinet walls (z=620..820)
    bot = s3d.at(s3d.material(s3d.box("cabinet_bottom", 1340, 680, 40), *OAK), z=620)
    wall_l = s3d.at(s3d.material(s3d.box("cabinet_wall_l", 40, 680, 200), *OAK), x=-650, z=620)
    wall_r = s3d.at(s3d.material(s3d.box("cabinet_wall_r", 40, 680, 200), *OAK), x=650, z=620)
    wall_f = s3d.at(s3d.material(s3d.box("cabinet_wall_f", 1260, 40, 200), *OAK), y=-320, z=620)
    wall_b = s3d.at(s3d.material(s3d.box("cabinet_wall_b", 1260, 40, 200), *OAK), y=320, z=620)
    parts.extend([bot, wall_l, wall_r, wall_f, wall_b])

    # Grass pitch (z=780..792) + white center line & center circle
    pitch = s3d.at(s3d.material(s3d.box("grass_pitch", 1260, 600, 12), *GRASS), z=780)
    mid_line = s3d.at(s3d.material(s3d.box("center_line", 12, 600, 4), *WHITE), z=792)
    with s3d.facets(12):
        center_ring = s3d.at(
            s3d.material(s3d.torus("center_circle", 220, 10), *WHITE),
            z=792,
        )
    parts.extend([pitch, mid_line, center_ring])

    # 8 chrome rods with red/blue players (z=800..880)
    with s3d.facets(8):
        for i in range(8):
            rx = -480 + i * 137
            is_red = i % 2 == 0
            mat = RED if is_red else BLUE
            rod = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_rod_{i}", 16, 760), *CHROME),
                x=rx,
                y=-380,
                z=800,
                rx=-90,
            )
            grip = s3d.at(
                s3d.material(s3d.cylinder(f"rod_grip_{i}", 34, 90), *STEEL),
                x=rx,
                y=-380,
                z=800,
                rx=-90,
            )
            player = s3d.at(
                s3d.material(s3d.box(f"player_{i}", 44, 44, 60), *mat),
                x=rx,
                y=-120 if is_red else 120,
                z=792,
            )
            parts.extend([rod, grip, player])

    return s3d.assembly("hobby_foosball_table_arcade", *parts)
