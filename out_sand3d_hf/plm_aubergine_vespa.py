"""Retro aubergine-plum metallic motor scooter with chrome headlamp, leather saddle, and rear luggage rack."""
import sand3d as s3d

PLUM_PAINT = ("painted_metal", "#581D48")
CREAM = ("glossy_plastic", "#EDE3D2")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#1F1E22")
LEATHER = ("leather", "#4B2B23")
LIGHT = ("light", "#FFE699")

WHEEL_D = 380
TIRE_W = 90
WHEELBASE = 1040


def build():
    parts = []
    # Front and rear tires + chrome rims (use s3d.box/extrude-free upright or shift deck_z=-20 to match ry=90 center)
    with s3d.facets(12):
        for name, wy in [("rear", WHEELBASE // 2), ("front", -WHEELBASE // 2)]:
            tire = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, TIRE_W), *RUBBER), ry=90), x=-TIRE_W // 2, y=wy, z=-WHEEL_D // 2)
            rim = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"{name}_rim", WHEEL_D - 110, TIRE_W + 14), *CHROME), ry=90), x=-(TIRE_W + 14) // 2, y=wy, z=-WHEEL_D // 2)
            axle = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"{name}_axle", 34, TIRE_W + 30), *CHROME), ry=90), x=-(TIRE_W + 30) // 2, y=wy, z=-WHEEL_D // 2)
            parts.extend([tire, rim, axle])

    # Front fork legs connecting front axle to fender & legshield
    for idx, fx in enumerate([-56, 56]):
        fork = s3d.at(s3d.material(s3d.box(f"front_fork_{idx}", 22, 34, 340), *CHROME), x=fx, y=-WHEELBASE // 2, z=-17)
        parts.append(fork)

    # Floorboard deck connecting front and rear chassis
    deck_z = -20
    floorboard = s3d.at(s3d.material(s3d.box("scooter_floorboard", 340, 740, 44), *CREAM), x=0, y=-100, z=deck_z)
    center_tunnel = s3d.at(s3d.material(s3d.box("center_tunnel", 110, 560, 56), *PLUM_PAINT), x=0, y=-30, z=deck_z + 44)
    parts.extend([floorboard, center_tunnel])

    # Rear engine cowl / plum body shell + rear swingarm connecting rear axle to cowl
    rear_swingarm = s3d.at(s3d.material(s3d.box("rear_swingarm", 140, 240, 240), *CHROME), x=0, y=460, z=-190)
    rear_cowl = s3d.at(s3d.material(s3d.box("rear_plum_cowl", 380, 520, 320), *PLUM_PAINT), x=0, y=310, z=deck_z + 40)
    parts.extend([rear_swingarm, rear_cowl])

    # Leather saddle seat
    saddle = s3d.at(s3d.material(s3d.box("leather_saddle", 260, 420, 90), *LEATHER), x=0, y=260, z=deck_z + 360)
    parts.append(saddle)

    # Front legshield & steering column
    legshield = s3d.at(s3d.material(s3d.box("front_legshield", 360, 90, 540), *PLUM_PAINT), x=0, y=-340, z=deck_z + 10, rx=-12)
    front_fender = s3d.at(s3d.material(s3d.box("front_fender", 140, 280, 90), *PLUM_PAINT), x=0, y=-WHEELBASE // 2 + 20, z=140)
    parts.extend([legshield, front_fender])

    with s3d.facets(12):
        stem = s3d.at(s3d.material(s3d.cylinder("steering_stem", 54, 480), *CHROME), x=0, y=-340, z=deck_z + 320)
        handlebar = s3d.at(s3d.at(s3d.material(s3d.cylinder("handlebar_tube", 34, 520), *CHROME), ry=90), x=-260, y=-340, z=deck_z + 790)
        grip_l = s3d.at(s3d.at(s3d.material(s3d.cylinder("grip_left", 46, 120), *RUBBER), ry=90), x=-290, y=-340, z=deck_z + 790)
        grip_r = s3d.at(s3d.at(s3d.material(s3d.cylinder("grip_right", 46, 120), *RUBBER), ry=90), x=170, y=-340, z=deck_z + 790)
        headlamp_housing = s3d.at(s3d.at(s3d.material(s3d.cylinder("headlamp_bezel", 140, 90), *CHROME), rx=90), x=0, y=-345, z=deck_z + 730)
        headlamp_lens = s3d.at(s3d.at(s3d.material(s3d.cylinder("headlamp_glow", 116, 20), *LIGHT), rx=90), x=0, y=-419, z=deck_z + 730)
        parts.extend([stem, handlebar, grip_l, grip_r, headlamp_housing, headlamp_lens])

    # Rear chrome luggage rack & kickstand
    rack_base = s3d.at(s3d.material(s3d.box("rear_luggage_rack", 240, 200, 18), *CHROME), x=0, y=540, z=deck_z + 352)
    kickstand = s3d.at(s3d.material(s3d.box("kickstand_leg", 24, 24, 175), *CHROME), x=-110, y=20, z=-190, ry=14)
    parts.extend([rack_base, kickstand])

    return s3d.assembly("plm_aubergine_vespa", *parts)
