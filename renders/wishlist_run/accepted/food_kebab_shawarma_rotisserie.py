"""Vertical gyro/shawarma rotisserie grill with glowing ceramic burners and meat cone."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D8")
BURNER = ("light", "#FF5A1A")
CHROME = ("chrome", "#D8DEE6")
OAK = ("oak", "#8C4A24")


def build():
    parts = []
    # 3-sided brushed_steel radiant housing (420 x 480 x 680)
    base_plate = s3d.at(
        s3d.material(s3d.box("rotisserie_base_plate", 420, 480, 24), *STEEL),
        z=0,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("rotisserie_back_wall", 420, 24, 656), *STEEL),
        y=228,
        z=24,
    )
    side_l = s3d.at(
        s3d.material(s3d.box("rotisserie_side_left", 24, 456, 656), *STEEL),
        x=-198,
        y=-12,
        z=24,
    )
    side_r = s3d.at(
        s3d.material(s3d.box("rotisserie_side_right", 24, 456, 656), *STEEL),
        x=198,
        y=-12,
        z=24,
    )
    top_bar = s3d.at(
        s3d.material(s3d.box("rotisserie_top_bar", 420, 24, 24), *STEEL),
        y=-228,
        z=656,
    )
    parts.extend([base_plate, back_wall, side_l, side_r, top_bar])

    # Glowing ceramic burner bars on back wall
    for bz in (140, 320, 500):
        burner = s3d.at(
            s3d.material(s3d.box(f"ceramic_burner_{bz}", 320, 20, 24), *BURNER),
            y=206,
            z=bz,
        )
        parts.append(burner)

    # Central chrome skewer + oak meat cone
    with s3d.facets(8):
        skewer = s3d.at(
            s3d.material(s3d.cylinder("chrome_skewer", 24, 620), *CHROME),
            y=-20,
            z=24,
        )
        meat_cone = s3d.at(
            s3d.material(s3d.cone("oak_meat_cone", 260, 420, d2=110), *OAK),
            y=-20,
            z=120,
        )
        parts.extend([skewer, meat_cone])

    return s3d.assembly("food_kebab_shawarma_rotisserie", *parts)
