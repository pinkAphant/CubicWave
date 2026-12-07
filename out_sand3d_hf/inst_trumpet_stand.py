"""Gleaming brass Bb trumpet mounted vertically bell-down on a black tripod peg stand."""
import math
import sand3d as s3d

BRASS = ("brass", "#E2B84A")
STAND_METAL = ("painted_metal", "#24272B")
PEARL = ("glossy_plastic", "#F3F2EE")
FELT = ("velvet", "#2A2C30")

W, D, H = 180, 180, 520


def build():
    parts = []
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("stand_hub", 28, 36), *STAND_METAL), z=58)
        parts.append(hub)
        for idx, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            fx = round(96 * math.cos(rad))
            fy = round(96 * math.sin(rad))
            foot = s3d.at(s3d.material(s3d.cylinder(f"stand_foot_{idx+1}", 18, 12), *FELT), x=fx, y=fy, z=0)
            dx, dy, dz = -fx, -fy, 64
            length = round(math.hypot(math.hypot(dx, dy), dz)) + 10
            yaw = round(math.degrees(math.atan2(dy, dx)), 2)
            pitch = round(math.degrees(math.atan2(math.hypot(dx, dy), dz)), 2)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"stand_leg_{idx+1}", 12, length), *STAND_METAL),
                x=fx, y=fy, z=8, ry=pitch, rz=yaw,
            )
            parts.extend([foot, leg])

        peg = s3d.at(s3d.material(s3d.cone("felt_bell_peg", 92, 160, d2=26), *FELT), z=90)
        parts.append(peg)

    with s3d.facets(8):
        bell = s3d.at(s3d.material(s3d.cone("brass_bell", 124, 180, d2=26), *BRASS), x=0, y=0, z=110)
        bell_pipe = s3d.at(s3d.material(s3d.cylinder("bell_stem_pipe", 20, 150), *BRASS), x=0, y=0, z=286)
        parts.extend([bell, bell_pipe])

    with s3d.facets(6):
        leadpipe = s3d.at(s3d.material(s3d.cylinder("leadpipe_tube", 16, 224), *BRASS), x=36, y=0, z=246)
        tuning_bend = s3d.at(s3d.material(s3d.box("tuning_slide_bend", 52, 18, 22), *BRASS), x=18, y=0, z=240)
        upper_bend = s3d.at(s3d.material(s3d.box("upper_bow_bend", 52, 18, 22), *BRASS), x=18, y=0, z=424)
        mouthpiece_stem = s3d.at(s3d.material(s3d.cylinder("mouthpiece_stem", 14, 46), *BRASS), x=36, y=0, z=460)
        mouthpiece_cup = s3d.at(s3d.material(s3d.cone("mouthpiece_cup", 16, 24, d2=28), *BRASS), x=36, y=0, z=496)
        parts.extend([leadpipe, tuning_bend, upper_bend, mouthpiece_stem, mouthpiece_cup])

        for v_i, vz in enumerate((300, 340, 380)):
            casing = s3d.at(
                s3d.material(s3d.cylinder(f"valve_casing_{v_i+1}", 22, 68), *BRASS),
                x=20, y=22, z=vz, rx=90,
            )
            button = s3d.at(
                s3d.material(s3d.cylinder(f"valve_button_{v_i+1}", 16, 14), *PEARL),
                x=20, y=-44, z=vz, rx=90,
            )
            parts.extend([casing, button])

    return s3d.assembly("inst_trumpet_stand", *parts)
