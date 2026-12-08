"""Industrial twin-shaft scrap shredder with flared hopper and side gearbox."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
RUST = ("painted_metal", "#8C4228")
ROLLER = ("brushed_steel", "#969CA2")

W, D, H = 1150, 880, 1280


def build():
    parts = []
    for sx in (-480, 480):
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 70, 70, 420), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_deck", W, D, 60), *STEEL), z=420))

    # Flared top feed hopper (open top)
    hopper_outer = s3d.at(s3d.material(s3d.box("feed_hopper", 960, 680, 800), *RUST), z=480)
    hopper_cut = s3d.at(s3d.box("hopper_cavity", 880, 600, 800), z=560)
    parts.append(s3d.cut(hopper_outer, hopper_cut))

    # Twin counter-rotating toothed shredder rollers visible in throat
    with s3d.facets(10):
        for sy in (-120, 120):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shredder_roller_{sy}", 140, 880), *ROLLER), x=-440, y=sy, z=620, ry=90))

    # Side gearbox housing
    parts.append(s3d.at(s3d.material(s3d.box("gearbox_housing", 180, 420, 360), *STEEL), x=520, z=480))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gearbox_collar", 260, 120), *STEEL), x=520, z=660, ry=90))

    return s3d.assembly("recycler_twin_shaft_shredder", *parts)
