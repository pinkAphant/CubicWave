"""True-wireless earbuds charging pod with flip lid and two seated stem earbuds."""
import sand3d as s3d

WHITE = ("glossy_plastic", "#F2F4F6")
CHROME = ("chrome", "#D8DEE6")
DARK = ("plastic", "#23262C")


def build():
    with s3d.facets(20):
        # Lower charging case (58 x 46 x 24 at z=0..24)
        case_bot = s3d.at(
            s3d.material(s3d.box("pod_lower_case", 58, 46, 24), *WHITE),
            z=0,
        )

        # Two seated stem earbuds inside the open case
        bud_l = s3d.at(
            s3d.material(s3d.cylinder("earbud_left", 14, 22), *WHITE),
            x=-13,
            y=0,
            z=18,
        )
        bud_r = s3d.at(
            s3d.material(s3d.cylinder("earbud_right", 14, 22), *WHITE),
            x=13,
            y=0,
            z=18,
        )

        # Flip lid open on revolute joint around X at rear (y=+23, z=24)
        lid = s3d.at(
            s3d.material(s3d.box("pod_flip_lid", 58, 46, 10), *WHITE),
            y=0,
            z=24,
        )
        hinge = s3d.joint(
            "earbud_pod_hinge",
            lid,
            on=s3d.bbox(case_bot, "+Y+Z"),
            kind="revolute",
            axis="X",
            range=(0, 105),
        )

    return s3d.assembly("earbuds_charging_pod_open", case_bot, bud_l, bud_r, hinge)
