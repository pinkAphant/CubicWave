"""Polished brass tenor slide trombone on a black steel tripod bell peg stand."""
import math
import sand3d as s3d

BRASS = ("brass", "#E2B84A")
STEEL = ("steel", "#24272B")
FELT = ("velvet", "#2B2D32")

W, D, H = 360, 360, 1180


def build():
    parts = []
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("stand_hub", 40, 44), *STEEL), z=110)
        parts.append(hub)

        for idx, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            fx = round(200 * math.cos(rad))
            fy = round(200 * math.sin(rad))
            foot = s3d.at(s3d.material(s3d.cylinder(f"stand_foot_{idx+1}", 24, 16), *FELT), x=fx, y=fy, z=0)
            dx, dy, dz = -fx, -fy, 118
            length = round(math.hypot(math.hypot(dx, dy), dz)) + 10
            yaw = round(math.degrees(math.atan2(dy, dx)), 2)
            pitch = round(math.degrees(math.atan2(math.hypot(dx, dy), dz)), 2)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"stand_leg_{idx+1}", 16, length), *STEEL),
                x=fx, y=fy, z=10, ry=pitch, rz=yaw,
            )
            parts.extend([foot, leg])

        peg_mast = s3d.at(s3d.material(s3d.cylinder("bell_peg_mast", 22, 430), *STEEL), z=150)
        peg_cone = s3d.at(s3d.material(s3d.cone("felt_bell_peg", 110, 160, d2=36), *FELT), z=460)
        parts.extend([peg_mast, peg_cone])

    with s3d.facets(12):
        bell_flare = s3d.at(
            s3d.material(s3d.cone("brass_bell_flare", 210, 230, d2=44), *BRASS),
            x=-45, y=0, z=430,
        )
        bell_stem = s3d.at(
            s3d.material(s3d.cylinder("bell_stem_tube", 28, 496), *BRASS),
            x=-45, y=0, z=656,
        )
        tuning_outer = s3d.at(
            s3d.material(s3d.cylinder("tuning_slide_tube", 24, 240), *BRASS),
            x=-105, y=0, z=910,
        )
        tuning_bow = s3d.at(
            s3d.material(s3d.box("upper_tuning_bow", 86, 20, 34), *BRASS),
            x=-75, y=0, z=1146,
        )
        tuning_lower = s3d.at(
            s3d.material(s3d.box("lower_tuning_brace", 86, 16, 18), *BRASS),
            x=-75, y=0, z=914,
        )
        bell_brace = s3d.at(
            s3d.material(s3d.box("bell_cross_brace", 104, 18, 18), *BRASS),
            x=-10, y=0, z=780,
        )
        parts.extend([bell_flare, bell_stem, tuning_outer, tuning_bow, tuning_lower, bell_brace])

    with s3d.facets(8):
        slide_outer = s3d.at(
            s3d.material(s3d.cylinder("hand_slide_outer_tube", 18, 760), *BRASS),
            x=68, y=0, z=210,
        )
        slide_inner = s3d.at(
            s3d.material(s3d.cylinder("hand_slide_inner_tube", 18, 760), *BRASS),
            x=22, y=0, z=210,
        )
        slide_bow = s3d.at(
            s3d.material(s3d.box("hand_slide_bottom_bow", 66, 22, 26), *BRASS),
            x=45, y=0, z=190,
        )
        slide_brace = s3d.at(
            s3d.material(s3d.box("hand_slide_grip_brace", 64, 18, 18), *BRASS),
            x=45, y=0, z=840,
        )
        mouthpiece = s3d.at(
            s3d.material(s3d.cone("trombone_mouthpiece", 22, 42, d2=36), *BRASS),
            x=22, y=0, z=968,
        )

    slide_group = s3d.group(
        "hand_slide_group",
        slide_outer, slide_inner, slide_bow, slide_brace, mouthpiece,
    )

    slide_joint = s3d.joint(
        "slide_prismatic",
        slide_group,
        on=s3d.bbox(bell_brace, "+X"),
        kind="prismatic",
        axis="Z",
        range=(0, 320),
    )
    parts.append(slide_joint)

    return s3d.assembly("inst_trombone_stand", *parts)
