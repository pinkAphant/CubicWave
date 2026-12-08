"""Grand Thanksgiving harvest dining table with trestle base, linen runner, and 8 place settings."""
import sand3d as s3d

OAK = ("oak", "#634024")
LINEN = ("fabric", "#D8CEBC")
BRASS = ("brass", "#C99A3B")
CERAMIC = ("ceramic", "#EAE4D4")

W, D, H = 2200, 1050, 780


def build():
    parts = []
    # Heavy oak plank trestle table (top at z=740, runner + candlesticks reach z=780)
    for i in range(5):
        y = -420 + i * 210
        plank = s3d.at(s3d.material(s3d.box(f"table_plank_{i}", W, 200, 44), *OAK), y=y, z=696)
        parts.append(plank)

    # Twin trestle legs + stretcher beam
    for sx in (-880, 880):
        leg_f = s3d.at(s3d.material(s3d.box(f"trestle_leg_f_{sx}", 90, 90, 696), *OAK), x=sx, y=-420, z=0)
        leg_b = s3d.at(s3d.material(s3d.box(f"trestle_leg_b_{sx}", 90, 90, 696), *OAK), x=sx, y=420, z=0)
        parts.extend([leg_f, leg_b])

    stretcher = s3d.at(s3d.material(s3d.box("trestle_stretcher", 1760, 110, 90), *OAK), z=220)
    parts.append(stretcher)

    # Linen table runner
    runner = s3d.at(s3d.material(s3d.box("linen_runner", 1600, 420, 12), *LINEN), z=740)
    parts.append(runner)

    # 8 ceramic place settings (4 along front y=-360, 4 along back y=360)
    with s3d.facets(8):
        for i, px in enumerate((-750, -250, 250, 750)):
            for side, py in enumerate((-360, 360)):
                plate = s3d.at(s3d.material(s3d.cylinder(f"place_plate_{i}_{side}", 240, 16), *CERAMIC), x=px, y=py, z=740)
                parts.append(plate)

        # Twin brass candlesticks on runner
        for sx in (-220, 220):
            stick = s3d.at(s3d.material(s3d.cylinder(f"candlestick_{sx}", 44, 120), *BRASS), x=sx, z=752)
            parts.append(stick)

    return s3d.assembly("sd_pilgrim_table_trestle_banquet_set", *parts)
