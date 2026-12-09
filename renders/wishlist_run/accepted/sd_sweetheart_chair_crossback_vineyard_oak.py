"""Vineyard oak cross-back wedding chair with tie-on cushion and eucalyptus garland."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
FABRIC = ("fabric", "#EAE2D4")
LEAF = ("leaf", "#4E7838")

W, D, H = 480, 480, 900


def build():
    parts = []
    # Four oak legs (480 x 480 footprint)
    for name, lx, ly in [
        ("front_leg_l", -220, -220),
        ("front_leg_r", 220, -220),
        ("rear_leg_l", -220, 220),
        ("rear_leg_r", 220, 220),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 40, 40, 440), *OAK), x=lx, y=ly, z=0))

    # Seat frame rails + seat plank at z=440..480
    parts.append(s3d.at(s3d.material(s3d.box("seat_rail_front", 440, 32, 40), *OAK), y=-220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_rail_rear", 440, 32, 40), *OAK), y=220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_rail_left", 32, 440, 40), *OAK), x=-220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_rail_right", 32, 440, 40), *OAK), x=220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_plank", 440, 440, 24), *OAK), z=456))

    # Tie-on fabric cushion (z=480..516)
    parts.append(s3d.at(s3d.material(s3d.box("tie_on_cushion", 420, 420, 36), *FABRIC), z=480))

    # Rear backrest posts rising to z=900
    parts.append(s3d.at(s3d.material(s3d.box("back_post_l", 36, 36, 420), *OAK), x=-220, y=220, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("back_post_r", 36, 36, 420), *OAK), x=220, y=220, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("back_top_rail", 480, 36, 36), *OAK), y=220, z=864))

    # X-brace backrest slats (overlapping at center)
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_a", 32, 24, 420), *OAK), y=220, z=500, ry=22))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace_b", 32, 24, 420), *OAK), y=220, z=500, ry=-22))

    # Eucalyptus garland draped across back_top_rail
    with s3d.facets(6):
        for i, gx in enumerate([-140, -70, 0, 70, 140]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"eucalyptus_bud_{i}", 44), *LEAF), x=gx, y=204, z=866))

    return s3d.assembly("sd_sweetheart_chair_crossback_vineyard_oak", *parts)
