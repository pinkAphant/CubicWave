"""Four-wheel senior mobility scooter with swivel captain seat and tiller."""
import sand3d as s3d

BODY = ("plastic", "#B82828")
LEATHER = ("leather", "#242628")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#3A3F45")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    # Four solid rubber wheels (12-facet cylinders) at z=0
    with s3d.facets(12):
        for side, wx in [("left", -280), ("right", 280)]:
            for end, wy in [("rear", -420), ("front", 420)]:
                wh = s3d.at(s3d.material(s3d.cylinder(f"wheel_{side}_{end}", 220, 60), *RUBBER), x=wx - 30, y=wy, z=110, ry=90)
                parts.append(wh)

    # Shrouded base chassis (640 x 1240 x 220 at z=120..340)
    chassis = s3d.at(s3d.material(s3d.box("scooter_chassis", 640, 1240, 220), *BODY), x=0, y=0, z=120)
    parts.append(chassis)

    # Swivel captain seat with armrests
    seat_post = s3d.at(s3d.material(s3d.box("seat_pedestal", 160, 160, 180), *STEEL), x=0, y=-180, z=340)
    seat_cushion = s3d.at(s3d.material(s3d.box("captain_seat_cushion", 420, 420, 110), *LEATHER), x=0, y=-180, z=520)
    seat_back = s3d.at(s3d.material(s3d.box("captain_seat_back", 420, 100, 460), *LEATHER), x=0, y=-360, z=580)
    parts.extend([seat_post, seat_cushion, seat_back])

    for side, sx in [("left", -260), ("right", 260)]:
        armrest = s3d.at(s3d.material(s3d.box(f"armrest_{side}", 60, 280, 60), *LEATHER), x=sx, y=-160, z=700)
        parts.append(armrest)

    # Tiller column + handlebars + front wire basket on revolute joint `steer_tiller`
    tiller_col = s3d.at(s3d.material(s3d.box("tiller_column", 80, 80, 680), *STEEL), x=0, y=420, z=340)
    handlebar = s3d.at(s3d.material(s3d.box("handlebar_cross", 480, 60, 50), *STEEL), x=0, y=420, z=1020)
    grip_l = s3d.at(s3d.material(s3d.box("grip_left", 80, 70, 70), *RUBBER), x=-240, y=420, z=1010)
    grip_r = s3d.at(s3d.material(s3d.box("grip_right", 80, 70, 70), *RUBBER), x=240, y=420, z=1010)
    basket_floor = s3d.at(s3d.material(s3d.box("basket_floor", 280, 240, 20), *CHROME), x=0, y=420, z=720)
    basket_front = s3d.at(s3d.material(s3d.box("basket_front", 280, 20, 160), *CHROME), x=0, y=530, z=740)
    basket_back = s3d.at(s3d.material(s3d.box("basket_back", 280, 20, 160), *CHROME), x=0, y=310, z=740)
    basket_l = s3d.at(s3d.material(s3d.box("basket_left", 20, 240, 160), *CHROME), x=-130, y=420, z=740)
    basket_r = s3d.at(s3d.material(s3d.box("basket_right", 20, 240, 160), *CHROME), x=130, y=420, z=740)
    tiller_grp = s3d.group("tiller_group", tiller_col, handlebar, grip_l, grip_r, basket_floor, basket_front, basket_back, basket_l, basket_r)
    parts.append(s3d.joint("steer_tiller", tiller_grp, on=s3d.bbox(chassis, "+Y+Z"), kind="revolute", axis="Z", range=(-45, 45)))

    return s3d.assembly("kart_mobility_basket_scooter", *parts)
