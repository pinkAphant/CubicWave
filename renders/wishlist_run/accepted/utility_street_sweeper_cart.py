"""Compact urban street-sweeper truck with twin curb brooms and rear hopper."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D8A424")
DARK = ("plastic", "#242628")
GLASS = ("glass", "#9ED0EC")
BEACON = ("light", "#FFAA28")
STEEL = ("steel", "#343A40")

WHEEL_D = 520
WHEEL_R = WHEEL_D // 2


def _wheel(name, x_pos, y_pos):
    with s3d.facets(12):
        tire = s3d.at(s3d.material(s3d.cylinder(name, WHEEL_D, 180), *DARK),
                      x=x_pos - 90, y=y_pos, z=WHEEL_R, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 220, 200), *STEEL),
                      x=x_pos - 100, y=y_pos, z=WHEEL_R, ry=90)
    return [tire, hub]


def build():
    parts = []
    # Four wheels seated at z=0
    for wx in (-620, 620):
        for wy in (-960, 960):
            parts.extend(_wheel(f"wheel_{wx}_{wy}", wx, wy))

    # Main chassis deck (z=260..420)
    chassis = s3d.at(s3d.material(s3d.box("chassis_deck", 1180, 2960, 160), *YELLOW), z=260)
    parts.append(chassis)

    # Rear vacuum hopper (z=420..1420)
    hopper = s3d.at(s3d.material(s3d.box("vacuum_hopper", 1240, 1480, 1000), *YELLOW), y=680, z=420)
    hopper_lid = s3d.at(s3d.material(s3d.box("hopper_lid", 1260, 1500, 80), *DARK), y=680, z=1420)
    parts.extend([hopper, hopper_lid])

    # Front glass cab (z=420..1560)
    cab_floor = s3d.at(s3d.material(s3d.box("cab_floor", 1160, 1080, 60), *YELLOW), y=-880, z=420)
    cab_roof = s3d.at(s3d.material(s3d.box("cab_roof", 1180, 1100, 80), *YELLOW), y=-880, z=1480)
    cab_back = s3d.at(s3d.material(s3d.box("cab_back_wall", 1140, 60, 1000), *YELLOW), y=-360, z=480)
    parts.extend([cab_floor, cab_roof, cab_back])

    # Windshield & side glass
    windshield = s3d.at(s3d.material(s3d.box("windshield", 1080, 24, 920), *GLASS), y=-1400, z=500)
    parts.append(windshield)
    for sx in (-560, 560):
        side_glass = s3d.at(s3d.material(s3d.box(f"side_glass_{sx}", 24, 960, 880), *GLASS), x=sx, y=-880, z=520)
        parts.append(side_glass)

    # Amber beacon on cab roof (z=1560..1720)
    with s3d.facets(12):
        beacon = s3d.at(s3d.material(s3d.cylinder("amber_beacon", 180, 160), *BEACON), y=-880, z=1560)
        parts.append(beacon)

    # Twin spinning curb broom discs up front (z=0..520)
    with s3d.facets(12):
        for bx in (-420, 420):
            broom = s3d.at(s3d.material(s3d.cylinder(f"curb_broom_{bx}", 520, 120), *DARK),
                           x=bx, y=-1560, z=260, rx=90)
            parts.append(broom)

    return s3d.assembly("utility_street_sweeper_cart", *parts)
