"""Acoustic hi-hat cymbal stand with articulated footboard pedal."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D4D9DF")
RUBBER = ("rubber", "#1C1E22")
ALU = ("aluminium", "#B8BEC4")
BRASS = ("brass", "#DFB44D")


def build():
    parts = []

    with s3d.facets(6):
        # Tripod chrome rubber-footed base at z=0 (460 x 460 mm)
        for i, (angle, rad_r, leg_l) in enumerate(((180, 270, 292), (290, 233, 255), (70, 233, 255))):
            rad = math.radians(angle)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 16, leg_l), *CHROME),
                x=-rad_r * math.sin(rad),
                y=rad_r * math.cos(rad),
                z=0,
                rx=68,
                rz=angle,
            )
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{i}", 22, 20), *RUBBER),
                x=-rad_r * math.sin(rad),
                y=rad_r * math.cos(rad),
                z=0,
            )
            parts.extend([leg, foot])

        hub = s3d.at(
            s3d.material(s3d.cylinder("tripod_hub", 38, 56), *CHROME),
            x=0,
            y=0,
            z=75,
        )
        lower_tube = s3d.at(
            s3d.material(s3d.cylinder("lower_tube", 24, 636), *CHROME),
            x=0,
            y=0,
            z=4,
        )
        upper_tube = s3d.at(
            s3d.material(s3d.cylinder("upper_tube", 18, 360), *CHROME),
            x=0,
            y=0,
            z=620,
        )
        pull_rod = s3d.at(
            s3d.material(s3d.cylinder("pull_rod", 10, 84), *CHROME),
            x=0,
            y=0,
            z=930,
        )
        clutch = s3d.at(
            s3d.material(s3d.cylinder("hihat_clutch", 30, 28), *RUBBER),
            x=0,
            y=0,
            z=982,
        )
        parts.extend([hub, lower_tube, upper_tube, pull_rod, clutch])

    # Hinged cast-aluminium footboard on revolute joint `pedal_hinge` (axis='X', range=(-20, 0))
    pedal_heel = s3d.at(
        s3d.material(s3d.box("pedal_heel", 84, 70, 20), *ALU),
        x=0,
        y=-35,
        z=0,
    )
    pedal_link = s3d.at(
        s3d.material(s3d.box("pedal_base_link", 32, 60, 10), *CHROME),
        x=0,
        y=-25,
        z=8,
    )
    footboard = s3d.at(
        s3d.material(s3d.box("cast_footboard", 76, 175, 16), *ALU),
        x=0,
        y=-135,
        z=22,
        rx=-14,
    )
    pedal_joint = s3d.joint(
        "pedal_hinge",
        footboard,
        on=s3d.bbox(pedal_heel, "-Y+Z"),
        kind="revolute",
        axis="X",
        range=(-20, 0),
    )
    parts.extend([pedal_heel, pedal_link])

    # Two stacked 360 mm dia x 10 mm thick chunky brass hi-hat cymbals
    with s3d.facets(12):
        bottom_cymbal = s3d.at(
            s3d.material(s3d.cone("bottom_hihat_cymbal", 360, 14, d2=340), *BRASS),
            x=0,
            y=0,
            z=935,
        )
        top_cymbal = s3d.at(
            s3d.material(s3d.cone("top_hihat_cymbal", 360, 14, d2=340), *BRASS),
            x=0,
            y=0,
            z=968,
        )
        top_bell = s3d.at(
            s3d.material(s3d.dome("top_hihat_bell", 100, 22), *BRASS),
            x=0,
            y=0,
            z=980,
        )
        parts.extend([bottom_cymbal, top_cymbal, top_bell])

    return s3d.assembly("inst_cymbal_hihat_stand", *parts, pedal_joint)
