"""Four-wheel senior mobility scooter seated at z=0."""
import sand3d as s3d

RED = ("plastic", "#b82828")
LEATHER = ("leather", "#242628")
RUBBER = ("rubber", "#1e2024")
STEEL = ("steel", "#2d323a")


def build():
    parts = []
    # Four solid rubber wheels (12-facet cylinders) at z=0
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-280, -420), (280, -420), (-280, 420), (280, 420))):
            wh = s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 240, 80), *RUBBER), x=wx - 40, y=wy, z=120, ry=90)
            parts.append(wh)

    # Shrouded base deck (z=120..240)
    base = s3d.at(s3d.material(s3d.box("scooter_base", 520, 1120, 120), *RED), z=120)
    parts.append(base)

    # Swivel captain seat with armrests
    seat_post = s3d.at(s3d.material(s3d.box("seat_post", 120, 120, 220), *STEEL), y=220, z=240)
    seat_cushion = s3d.at(s3d.material(s3d.box("seat_cushion", 460, 420, 110), *LEATHER), y=220, z=460)
    seat_back = s3d.at(s3d.material(s3d.box("seat_back", 460, 110, 480), *LEATHER), y=400, z=520)
    parts.extend([seat_post, seat_cushion, seat_back])
    for i, sx in enumerate((-260, 260)):
        arm = s3d.at(s3d.material(s3d.box(f"armrest_{i}", 60, 320, 60), *LEATHER), x=sx, y=220, z=640)
        parts.append(arm)

    # Tiller column + handlebars + front wire basket on revolute joint
    tiller_col = s3d.at(s3d.material(s3d.box("tiller_column", 90, 90, 760), *STEEL), y=-420, z=240)
    handlebar = s3d.at(s3d.material(s3d.box("handlebar", 520, 60, 60), *RUBBER), y=-420, z=960)
    basket = s3d.at(s3d.material(s3d.box("front_basket", 340, 260, 220), *STEEL), y=-480, z=620)
    tiller_grp = s3d.group("tiller_group", tiller_col, handlebar, basket)
    parts.append(s3d.joint("steer_tiller", tiller_grp, on=s3d.bbox(base, "+Y-Z"), kind="revolute", axis="Z", range=(-45, 45)))

    return s3d.assembly("kart_mobility_basket_scooter", *parts)
