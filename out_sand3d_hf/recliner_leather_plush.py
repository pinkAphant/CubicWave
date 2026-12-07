"""Plush dark-brown leather living-room recliner seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2C3034")
LEATHER_DARK = ("leather", "#533120")
LEATHER_BACK = ("leather", "#5F3926")
LEVER = ("painted_metal", "#3A3D42")


def build():
    # Low steel rocker-recliner base frame (640 x 720 x 90 at z=0)
    base_frame = s3d.at(
        s3d.material(s3d.box("rocker_base_frame", 640, 720, 90), *STEEL),
        y=20,
        z=0,
    )

    # Thick padded leather seat box (620 x 760 x 260 at z=90..350) + seat cushion (z=350..460)
    seat_box = s3d.at(
        s3d.material(s3d.box("leather_seat_box", 620, 760, 260), *LEATHER_DARK),
        y=10,
        z=90,
    )
    seat_cushion = s3d.at(
        s3d.material(s3d.box("seat_cushion", 610, 680, 110), *LEATHER_DARK),
        y=-20,
        z=350,
    )

    # Twin pillow-top arms (155 x 860 x 580 -> spans x=-465..+465 = 930 mm, plus lever = 940 mm)
    arm_l = s3d.at(
        s3d.material(s3d.box("pillow_arm_l", 155, 860, 580), *LEATHER_DARK),
        x=-385,
        y=10,
        z=90,
    )
    arm_r = s3d.at(
        s3d.material(s3d.box("pillow_arm_r", 155, 860, 580), *LEATHER_DARK),
        x=385,
        y=10,
        z=90,
    )

    # Right-side painted_metal release lever
    lever = s3d.at(
        s3d.material(s3d.box("release_lever", 20, 90, 36), *LEVER),
        x=468,
        y=-120,
        z=360,
    )

    # Separate plush split-pillow backrest (660 x 220 x 600, z=420..1020) hinged at seat rear
    backrest = s3d.at(
        s3d.material(s3d.box("split_pillow_backrest", 660, 220, 600), *LEATHER_BACK),
        y=370,
        z=420,
    )
    hinge_back = s3d.joint(
        "recline_back",
        backrest,
        on=s3d.bbox(seat_box, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 38),
    )

    # Separate front padded footrest panel (620 x 80 x 310, y=-480..-400, z=90..400) hinged at front seat edge
    footrest = s3d.at(
        s3d.material(s3d.box("padded_footrest", 620, 80, 310), *LEATHER_DARK),
        y=-440,
        z=90,
    )
    hinge_foot = s3d.joint(
        "footrest_hinge",
        footrest,
        on=s3d.bbox(seat_box, "-Y-Z"),
        kind="revolute",
        axis="-X",
        range=(0, 82),
    )

    return s3d.assembly(
        "recliner_leather_plush",
        base_frame,
        seat_box,
        seat_cushion,
        arm_l,
        arm_r,
        lever,
        hinge_back,
        hinge_foot,
    )
