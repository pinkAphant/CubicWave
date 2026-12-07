"""Championship gold loving-cup trophy."""
import sand3d as s3d

WALNUT = ("walnut", "#59361C")
BRASS = ("brass", "#DFB24C")


def build():
    # Stepped dark walnut square base plinth at z=0 (depth 124 so plate stays within 130 mm)
    plinth_low = s3d.at(
        s3d.material(s3d.box("walnut_plinth_base", 124, 124, 56), *WALNUT),
        y=3,
        z=0,
    )
    plinth_step = s3d.at(
        s3d.material(s3d.box("walnut_plinth_step", 104, 104, 24), *WALNUT),
        y=3,
        z=56,
    )
    plate = s3d.at(
        s3d.material(s3d.box("engraving_plate", 84, 10, 34), *BRASS),
        y=-60,
        z=11,
    )

    with s3d.facets(12):
        stem_foot = s3d.at(
            s3d.material(s3d.cone("stem_foot", 76, 24, d2=38), *BRASS),
            z=80,
        )
        stem_shaft = s3d.at(
            s3d.material(s3d.cylinder("stem_shaft", 28, 56), *BRASS),
            z=104,
        )
        stem_collar = s3d.at(
            s3d.material(s3d.cylinder("stem_collar", 44, 16), *BRASS),
            z=160,
        )

        cup_profile = s3d.poly([
            (0, 0),
            (24, 0),
            (48, 56),
            (65, 148),
            (65, 164),
            (53, 164),
            (53, 146),
            (34, 62),
            (0, 18),
        ])
        cup = s3d.at(
            s3d.material(s3d.revolve("goblet_cup", cup_profile, angle=360), *BRASS),
            z=176,
        )

    c_pts = [
        (46, 18),
        (78, 12),
        (95, 48),
        (95, 106),
        (78, 134),
        (56, 134),
        (56, 120),
        (72, 120),
        (81, 100),
        (81, 52),
        (70, 28),
        (46, 30),
    ]
    handle_r = s3d.at(
        s3d.material(s3d.extrude("handle_right", s3d.poly(c_pts), 14), *BRASS),
        z=190,
        rx=90,
    )
    handle_r = s3d.at(handle_r, y=0, z=190)

    handle_l_pts = [(-x, z) for (x, z) in reversed(c_pts)]
    handle_l = s3d.at(
        s3d.material(s3d.extrude("handle_left", s3d.poly(handle_l_pts), 14), *BRASS),
        z=190,
        rx=90,
    )
    handle_l = s3d.at(handle_l, y=0, z=190)

    return s3d.assembly(
        "decor_trophy_cup_gold",
        plinth_low,
        plinth_step,
        plate,
        stem_foot,
        stem_shaft,
        stem_collar,
        cup,
        handle_r,
        handle_l,
    )
