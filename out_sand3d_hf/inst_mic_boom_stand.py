"""Stage vocal microphone on a tripod boom stand with tilting boom arm."""
import math
import sand3d as s3d

METAL = ("painted_metal", "#24272C")
RUBBER = ("rubber", "#1A1C20")
CHARCOAL = ("painted_metal", "#383D44")
GRILLE = ("brushed_steel", "#CFD4DA")


def build():
    parts = []

    with s3d.facets(8):
        for i in range(3):
            angle = i * 120
            rad = math.radians(angle)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 18, 389), *METAL),
                x=-362 * math.sin(rad),
                y=362 * math.cos(rad),
                z=0,
                rx=68,
                rz=angle,
            )
            parts.append(leg)

        hub = s3d.at(
            s3d.material(s3d.cylinder("tripod_hub", 48, 72), *METAL),
            x=0,
            y=0,
            z=105,
        )
        lower_shaft = s3d.at(
            s3d.material(s3d.cylinder("lower_shaft", 24, 640), *METAL),
            x=0,
            y=0,
            z=160,
        )
        clutch = s3d.at(
            s3d.material(s3d.cylinder("height_clutch", 36, 48), *RUBBER),
            x=0,
            y=0,
            z=780,
        )
        upper_shaft = s3d.at(
            s3d.material(s3d.cylinder("upper_shaft", 18, 480), *METAL),
            x=0,
            y=0,
            z=820,
        )
        boom_clamp = s3d.at(
            s3d.material(s3d.cylinder("boom_clamp", 42, 44), *METAL),
            x=-22,
            y=0,
            z=1285,
            ry=90,
        )
        parts.extend([hub, lower_shaft, clutch, upper_shaft, boom_clamp])

        boom_arm = s3d.at(
            s3d.material(s3d.cylinder("boom_arm", 16, 420), *METAL),
            x=0,
            y=172,
            z=1215,
            rx=62,
        )
        counterweight = s3d.at(
            s3d.material(s3d.cylinder("counterweight", 34, 52), *RUBBER),
            x=0,
            y=185,
            z=1202,
            rx=62,
        )
        mic_clip = s3d.at(
            s3d.material(s3d.box("mic_clip", 28, 36, 36), *RUBBER),
            x=0,
            y=-182,
            z=1402,
        )
        mic_grip = s3d.at(
            s3d.material(s3d.cone("mic_grip", 24, 125, d2=36), *CHARCOAL),
            x=0,
            y=-180,
            z=1418,
            rx=42,
        )
        mic_grille = s3d.at(
            s3d.material(s3d.sphere("mic_grille", 50), *GRILLE),
            x=0,
            y=-228,
            z=1502,
        )
        boom_group = s3d.group(
            "boom_arm_group",
            boom_arm,
            counterweight,
            mic_clip,
            mic_grip,
            mic_grille,
        )

    tilt_joint = s3d.joint(
        "boom_tilt_hinge",
        boom_group,
        on=s3d.bbox(boom_clamp, "+Z"),
        kind="revolute",
        axis="X",
        range=(-45, 45),
    )

    return s3d.assembly("inst_mic_boom_stand", *parts, tilt_joint)
