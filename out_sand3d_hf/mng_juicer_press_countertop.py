"""Retro 1950s heavy-duty countertop mango juicer press with cast coral housing, fluted steel cup, and articulated lever arm."""
import sand3d as s3d

BASE_W, BASE_D, BASE_H = 220, 280, 40
COL_H = 380

CORAL = ("glossy_plastic", "#E5593F")
MANGO = ("glossy_plastic", "#F5A623")
STEEL = ("brushed_steel", "#BFC7CE")
CHROME = ("chrome", "#DCE2E8")
TEAK = ("walnut", "#6E4222")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Heavy horseshoe base seated at z = 0
    base = s3d.at(
        s3d.material(s3d.box("juicer_base_plate", BASE_W, BASE_D, BASE_H), *CORAL),
        z=0,
    )
    parts.append(base)

    # Rubber drip mat recessed on front of base
    drip_mat = s3d.at(
        s3d.material(s3d.box("drip_tray_mat", 160, 150, 14), *RUBBER),
        y=-45, z=BASE_H,
    )
    parts.append(drip_mat)

    with s3d.facets(12):
        # Fluted stainless juice cup seated on drip mat
        cup = s3d.cylinder("juice_cup", 130, 120)
        cup_cav = s3d.at(s3d.cylinder("juice_cup_cav", 106, 108), z=12)
        cup = s3d.cut(cup, cup_cav)
        s3d.material(cup, *STEEL)
        s3d.at(cup, y=-45, z=BASE_H + 14)
        parts.append(cup)

        # Rear cast column rising from base
        column = s3d.at(
            s3d.material(s3d.cylinder("press_column", 86, COL_H), *CORAL),
            y=75, z=BASE_H,
        )
        parts.append(column)

        # Chrome pinion housing cap + forward press head bridge arm
        gear_box = s3d.at(
            s3d.material(s3d.box("pinion_gear_housing", 110, 120, 110), *CHROME),
            y=55, z=BASE_H + COL_H - 40,
        )
        head_arm = s3d.at(
            s3d.material(s3d.box("press_head_arm", 70, 140, 54), *CORAL),
            y=-5, z=BASE_H + COL_H - 12,
        )
        parts.extend([gear_box, head_arm])

        # Stationary perforated strainer funnel + press plunger rod
        funnel = s3d.cone("strainer_funnel", 90, 90, d2=160)
        funnel_cav = s3d.at(s3d.cone("strainer_funnel_cav", 66, 80, d2=136), z=10)
        funnel = s3d.cut(funnel, funnel_cav)
        s3d.material(funnel, *STEEL)
        s3d.at(funnel, y=-45, z=BASE_H + 180)
        parts.append(funnel)

        plunger_rod = s3d.at(
            s3d.material(s3d.cylinder("plunger_rack_rod", 28, 150), *CHROME),
            y=-45, z=BASE_H + 260,
        )
        parts.append(plunger_rod)

    # Articulated pull-down lever arm with turned teak handle
    lever_arm = s3d.at(
        s3d.material(s3d.box("press_lever_arm", 26, 28, 320), *CHROME),
        x=68, y=55, z=BASE_H + COL_H + 10,
    )
    with s3d.facets(12):
        grip = s3d.at(
            s3d.material(s3d.cylinder("lever_teak_grip", 44, 130), *TEAK),
            x=68, y=55, z=BASE_H + COL_H + 330,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("lever_brass_finial", 48), *MANGO),
            x=68, y=55, z=BASE_H + COL_H + 460,
        )
    lever_grp = s3d.group("press_lever_group", lever_arm, grip, finial)
    s3d.joint(
        "juicer_lever_pivot",
        lever_grp,
        on=s3d.bbox(gear_box, "+X+Z"),
        kind="revolute",
        axis="X",
        range=(0, 115),
    )
    parts.append(lever_grp)

    return s3d.assembly("mng_juicer_press_countertop", *parts)
