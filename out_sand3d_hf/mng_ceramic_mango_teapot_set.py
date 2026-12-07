"""Tabletop mango-glazed ceramic teapot set on a round walnut serving tray with two tasting cups and sliced mango dish."""
import sand3d as s3d

TRAY_D = 460
TRAY_H = 30

WALNUT = ("walnut", "#5E3A20")
CERAMIC_MANGO = ("ceramic", "#F5A623")
CERAMIC_CREAM = ("ceramic", "#F4EAD5")
BRASS = ("brass", "#D8A84E")
LEAF = ("leaf", "#2E7D4F")


def build():
    parts = []
    with s3d.facets(12):
        # Round walnut serving tray seated at z = 0 (inner floor at z = 14, rim top at z = 30)
        tray = s3d.cylinder("walnut_serving_tray", TRAY_D, TRAY_H)
        tray_cav = s3d.at(s3d.cylinder("tray_recess_cav", TRAY_D - 40, 16), z=14)
        tray = s3d.cut(tray, tray_cav)
        s3d.material(tray, *WALNUT)
        s3d.at(tray, z=0)
        parts.append(tray)

        # Mango-glazed bulbous ceramic teapot (hollowed via cut)
        pot_body = s3d.sphere("teapot_mango_body", 170)
        pot_cav = s3d.at(s3d.cylinder("teapot_inner_cav", 120, 110), z=60)
        pot_body = s3d.cut(pot_body, pot_cav)
        s3d.material(pot_body, *CERAMIC_MANGO)
        s3d.at(pot_body, x=-60, y=20, z=14)
        parts.append(pot_body)

        # Teapot spout & arched brass handle
        spout = s3d.at(
            s3d.material(s3d.cone("teapot_spout", 42, 95, d2=24), *CERAMIC_MANGO),
            x=36, y=20, z=90, ry=48,
        )
        lid = s3d.at(
            s3d.material(s3d.cylinder("teapot_lid", 110, 24), *CERAMIC_CREAM),
            x=-60, y=20, z=164,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("teapot_leaf_finial", 34), *LEAF),
            x=-60, y=20, z=188,
        )
        handle_top = s3d.at(
            s3d.material(s3d.box("teapot_handle_arch", 110, 18, 18), *BRASS),
            x=-60, y=20, z=220,
        )
        handle_l = s3d.at(
            s3d.material(s3d.box("teapot_handle_strut_l", 18, 18, 86), *BRASS),
            x=-110, y=20, z=140,
        )
        handle_r = s3d.at(
            s3d.material(s3d.box("teapot_handle_strut_r", 18, 18, 86), *BRASS),
            x=-10, y=20, z=140,
        )
        parts.extend([spout, lid, finial, handle_top, handle_l, handle_r])

        # Two hollow ceramic tasting cups (inner floor at z = 24 != tray rim 30)
        for i, (cx, cy) in enumerate(((110, -80), (110, 80))):
            cup = s3d.cylinder(f"tasting_cup_{i}", 76, 68)
            cup_cav = s3d.at(s3d.cylinder(f"tasting_cup_cav_{i}", 54, 58), z=10)
            cup = s3d.cut(cup, cup_cav)
            s3d.material(cup, *CERAMIC_CREAM)
            s3d.at(cup, x=cx, y=cy, z=14)
            parts.append(cup)

        # Small dish with mango slices
        dish = s3d.at(
            s3d.material(s3d.cylinder("mango_slice_dish", 130, 20), *CERAMIC_CREAM),
            x=-40, y=-130, z=14,
        )
        parts.append(dish)
        for i, sx in enumerate((-62, -40, -18)):
            slice_w = s3d.at(
                s3d.material(s3d.box(f"mango_slice_{i}", 18, 56, 22), *CERAMIC_MANGO),
                x=sx, y=-130, z=34,
            )
            parts.append(slice_w)

    return s3d.assembly("mng_ceramic_mango_teapot_set", *parts)
