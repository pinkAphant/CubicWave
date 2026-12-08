"""Rustic pallet-wood summer lemonade bar with chalkboard header and spigot dispenser."""
import sand3d as s3d

OAK = ("oak", "#8F643E")
CHALK = ("painted_metal", "#24282E")
GLASS = ("glass", "#D8EEF4")
LEMON = ("water", "#FFE858")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Pallet-wood counter base (1180 x 620 x 920)
    for sx in (-540, 540):
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, 920), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1180, 620, 44), *OAK), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1080, 520, 32), *OAK), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("front_skirt", 1080, 24, 620), *OAK), y=-280, z=240))

    # Chalkboard sign header (z=924..1780)
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"sign_post_{sx}", 44, 44, 860), *OAK), x=sx, y=220, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("chalkboard_sign", 1120, 36, 320), *CHALK), y=220, z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("sign_roof", 1180, 120, 32), *OAK), y=220, z=1748))

    # Glass spigot dispenser filled with lemonade + brass tap + lemon basket
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dispenser_glass", 220, 340), *GLASS), x=-280, y=40, z=924))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lemonade_fill", 196, 240), *LEMON), x=-280, y=40, z=934))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_spigot", 28, 90), *STEEL), x=-280, y=-80, z=980, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lemon_basket", 240, 120), *OAK), x=280, y=40, z=924))
        parts.append(s3d.at(s3d.material(s3d.sphere("lemon_pile", 180), *LEMON), x=280, y=40, z=1004))

    return s3d.assembly("sd_lemonade_stand_rustic_pallet_crate_bar", *parts)
