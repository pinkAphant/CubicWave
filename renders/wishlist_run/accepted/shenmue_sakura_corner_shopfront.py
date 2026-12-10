"""Aged pine and mossy stone corner shopfront with glazed display and striped canopy."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
MOSS = ("rock", "#5C6B57")
GLASS = ("glass", "#88B8C8")
CANOPY_A = ("fabric", "#C8B898")
CANOPY_B = ("fabric", "#5C6B57")
SIGN = ("painted_metal", "#E8E0C8")

WIDTH = 2400
DEPTH = 2200
HEIGHT = 2400


def build():
    parts = []
    # Stone plinth base at z=0..120
    plinth = s3d.at(s3d.material(s3d.box("shop_plinth", WIDTH, DEPTH, 120), *MOSS), x=0, y=0, z=0)
    parts.append(plinth)

    # Rear wall at +Y (y=960..1100)
    rear_wall = s3d.at(s3d.material(s3d.box("shop_rear_wall", WIDTH, 140, HEIGHT - 120), *PINE), x=0, y=1030, z=120)
    parts.append(rear_wall)

    # Left side wall at -X (x=-1200..-1060)
    left_wall = s3d.at(s3d.material(s3d.box("shop_left_wall", 140, DEPTH - 140, HEIGHT - 120), *PINE), x=-1130, y=-70, z=120)
    parts.append(left_wall)

    # Right front corner pillar at +X (x=1060..1200, y=-1100..-960)
    right_pillar = s3d.at(s3d.material(s3d.box("shop_right_pillar", 140, 140, HEIGHT - 120), *MOSS), x=1130, y=-1030, z=120)
    parts.append(right_pillar)

    # Front header beam at -Y (z=2040..2400)
    front_header = s3d.at(s3d.material(s3d.box("shop_front_header", WIDTH, 140, 360), *PINE), x=0, y=-1030, z=2040)
    parts.append(front_header)

    # Front display window sill + glass pane (x=-1060..+260)
    sill = s3d.at(s3d.material(s3d.box("shop_display_sill", 1320, 140, 480), *MOSS), x=-300, y=-1030, z=120)
    glass = s3d.at(s3d.material(s3d.box("shop_display_glass", 1320, 24, 1440), *GLASS), x=-300, y=-1030, z=600)
    parts.extend([sill, glass])

    # Side door frame on -X (y=-960..-160)
    door_frame = s3d.at(s3d.material(s3d.box("shop_side_door_frame", 140, 800, 2040), *MOSS), x=-1130, y=-560, z=120)
    parts.append(door_frame)

    # Striped canopy awning projecting forward over -Y
    for i in range(6):
        sx = -1000 + i * 400
        stripe = s3d.at(
            s3d.material(s3d.box(f"canopy_stripe_{i}", 380, 420, 40), *(CANOPY_A if i % 2 == 0 else CANOPY_B)),
            x=sx,
            y=-1240,
            z=2000,
            rx=12,
        )
        parts.append(stripe)

    # Shop signboard on front header
    signboard = s3d.at(s3d.material(s3d.box("shop_signboard", 1400, 40, 240), *SIGN), x=0, y=-1120, z=2120)
    parts.append(signboard)

    return s3d.assembly("shenmue_sakura_corner_shopfront", *parts)
