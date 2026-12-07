"""Stylized low-poly 6-chamber rotary 40mm launcher game prop with spinning drum."""
import math
import sand3d as s3d

OLIVE = ("painted_metal", "#4A583E")
STEEL = ("steel", "#2E343B")
GUNMETAL = ("brushed_steel", "#58626C")
POLYMER = ("plastic", "#23272C")
GOLD = ("brass", "#D6A83A")
LENS = ("light", "#FF4C3B")


def build():
    parts = []

    # Pistol grip seated squarely at z=0 + trigger guard
    grip_base = s3d.at(
        s3d.material(s3d.box("rgl_grip_base", 32, 44, 12), *POLYMER),
        y=118,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("rgl_pistol_grip", 30, 40, 88), *POLYMER),
        y=114,
        z=8,
        rx=-14,
    )
    guard = s3d.at(
        s3d.material(s3d.box("rgl_trigger_guard", 18, 48, 28), *POLYMER),
        y=72,
        z=66,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("rgl_trigger", 8, 10, 20), *GOLD),
        y=80,
        z=72,
        rx=16,
    )
    parts.extend([grip_base, grip, guard, trigger])

    # Collapsible stock rail + buttplate (y=130..310)
    stock_bar = s3d.at(
        s3d.material(s3d.box("rgl_stock_bar", 26, 170, 24), *STEEL),
        y=220,
        z=122,
    )
    buttplate = s3d.at(
        s3d.material(s3d.box("rgl_buttplate", 40, 20, 110), *POLYMER),
        y=306,
        z=42,
    )
    parts.extend([stock_bar, buttplate])

    # Rear breech housing + upper bridge frame + front trunnion yoke
    breech_rear = s3d.at(
        s3d.material(s3d.box("rgl_breech_rear", 96, 62, 118), *STEEL),
        y=98,
        z=82,
    )
    top_bridge = s3d.at(
        s3d.material(s3d.box("rgl_top_bridge", 44, 210, 22), *OLIVE),
        y=-8,
        z=194,
    )
    front_yoke = s3d.at(
        s3d.material(s3d.box("rgl_front_yoke", 84, 38, 116), *STEEL),
        y=-104,
        z=84,
    )
    parts.extend([breech_rear, top_bridge, front_yoke])

    # 6-chamber rotary drum cylinder + 6 gold round caps on revolute joint
    drum_parts = []
    with s3d.facets(12):
        drum_core = s3d.at(
            s3d.material(s3d.cylinder("rgl_drum_core", 122, 128), *GUNMETAL),
            y=58,
            z=136,
            rx=90,
        )
        drum_parts.append(drum_core)
    with s3d.facets(8):
        for i in range(6):
            ang = i * (math.pi / 3.0)
            cx = math.sin(ang) * 34.0
            cz = 136.0 + math.cos(ang) * 34.0
            cap = s3d.at(
                s3d.material(s3d.cylinder(f"rgl_round_cap_{i + 1}", 30, 134), *GOLD),
                x=cx,
                y=61,
                z=cz,
                rx=90,
            )
            drum_parts.append(cap)
    drum_group = s3d.group("rgl_drum_group", *drum_parts)
    parts.append(
        s3d.joint(
            "drum_spin",
            drum_group,
            on=s3d.bbox(front_yoke, "+Y"),
            kind="revolute",
            axis="-Y",
            range=(0, 360),
        )
    )

    # Heavy wide-bore 40mm barrel + vented handguard shroud + vertical foregrip
    with s3d.facets(8):
        barrel = s3d.at(
            s3d.material(s3d.tube("rgl_barrel", 52, 40, 226), *STEEL),
            y=-120,
            z=166,
            rx=90,
        )
        foregrip = s3d.at(
            s3d.material(s3d.cylinder("rgl_vertical_foregrip", 30, 96), *POLYMER),
            y=-224,
            z=32,
        )
    shroud = s3d.at(
        s3d.material(s3d.box("rgl_barrel_shroud", 64, 152, 64), *OLIVE),
        y=-200,
        z=132,
    )
    under_rail = s3d.at(
        s3d.material(s3d.box("rgl_under_rail", 26, 118, 12), *GUNMETAL),
        y=-206,
        z=122,
    )
    parts.extend([barrel, foregrip, shroud, under_rail])

    # Top picatinny rail + reflex sight hood
    top_rail = s3d.at(
        s3d.material(s3d.box("rgl_top_rail", 24, 176, 10), *GUNMETAL),
        y=-4,
        z=216,
    )
    sight_hood = s3d.at(
        s3d.material(s3d.box("rgl_reflex_hood", 36, 48, 32), *STEEL),
        y=10,
        z=224,
    )
    sight_dot = s3d.at(
        s3d.material(s3d.box("rgl_reflex_reticle", 12, 8, 12), *LENS),
        y=-10,
        z=234,
    )
    parts.extend([top_rail, sight_hood, sight_dot])

    return s3d.assembly("armory_rotary_gl", *parts)
