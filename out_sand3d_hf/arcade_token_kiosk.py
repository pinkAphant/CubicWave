"""Arcade brass-token and card-reload kiosk machine (620x520x1680mm)."""
import sand3d as s3d

PURPLE = ("painted_metal", "#5A2C8A")
GOLD = ("painted_metal", "#F0C422")
MAGENTA = ("light", "#FF42A8")
DARK_STEEL = ("painted_metal", "#282C32")
BRASS = ("brass", "#D8A84E")


def build():
    # Lower armored pedestal with hollowed vault cavity (z=60..580), 500mm deep at y=+10
    base_floor = s3d.at(s3d.material(s3d.box("kiosk_base_floor", 620, 500, 60), *PURPLE), x=0, y=10, z=0)
    side_l = s3d.at(s3d.material(s3d.box("kiosk_side_l", 65, 500, 1340), *PURPLE), x=-277, y=10, z=60)
    side_r = s3d.at(s3d.material(s3d.box("kiosk_side_r", 65, 500, 1340), *PURPLE), x=277, y=10, z=60)
    back_wall = s3d.at(s3d.material(s3d.box("kiosk_back_wall", 490, 80, 1340), *PURPLE), x=0, y=220, z=60)
    upper_body = s3d.at(s3d.material(s3d.box("kiosk_upper_body", 490, 420, 820), *PURPLE), x=0, y=-30, z=580)

    # Recessed bill acceptor + brass token dispenser cup
    acceptor = s3d.at(s3d.material(s3d.box("bill_acceptor", 150, 20, 220), *DARK_STEEL), x=110, y=-248, z=1020)
    cup = s3d.at(s3d.material(s3d.box("token_dispenser_cup", 160, 40, 120), *BRASS), x=-100, y=-240, z=840)

    # Gold trim collar + glowing magenta TOKENS marquee canopy (z=1400..1680)
    collar = s3d.at(s3d.material(s3d.box("gold_marquee_collar", 620, 500, 50), *GOLD), x=0, y=10, z=1400)
    marquee = s3d.at(s3d.material(s3d.box("tokens_marquee_box", 610, 480, 200), *PURPLE), x=0, y=10, z=1450)
    marquee_glow = s3d.at(s3d.material(s3d.box("tokens_marquee_light", 540, 16, 140), *MAGENTA), x=0, y=-232, z=1480)
    crown = s3d.at(s3d.material(s3d.box("marquee_crown", 620, 500, 30), *GOLD), x=0, y=10, z=1650)

    # Heavy lower hinged service vault door (z=64..576)
    door_panel = s3d.at(s3d.material(s3d.box("vault_door_panel", 486, 24, 510), *GOLD), x=0, y=-234, z=64)
    door_handle = s3d.at(s3d.material(s3d.box("vault_door_handle", 22, 22, 80), *BRASS), x=-190, y=-249, z=280)
    door_grp = s3d.group("kiosk_vault_door_group", door_panel, door_handle)
    s3d.joint(
        "kiosk_vault_door",
        door_grp,
        on=s3d.bbox(side_r, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly(
        "arcade_token_kiosk",
        base_floor,
        side_l,
        side_r,
        back_wall,
        upper_body,
        acceptor,
        cup,
        collar,
        marquee,
        marquee_glow,
        crown,
        door_grp,
    )
