"""B-flat brass trumpet mounted bell-down on a peg stand (160x160x420 mm)."""
import sand3d as s3d

BRASS = ("brass", "#E5B83B")
CHROME = ("chrome", "#DCE2E8")
PEARL = ("plastic", "#F4F2EC")
BASE_BLK = ("plastic", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        # Peg stand base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("trumpet_peg_base", 160, 24), *BASE_BLK), z=0)
        peg = s3d.at(s3d.material(s3d.cylinder("trumpet_peg_post", 24, 120), *BASE_BLK), z=24)
        parts.extend([base, peg])

        # Flared brass bell seated on peg at z=144
        bell = s3d.at(s3d.material(s3d.cone("trumpet_bell", 118, 110, d2=34), *BRASS), z=144)
        bell_rim = s3d.at(s3d.material(s3d.torus("trumpet_bell_rim", 118, 10), *BRASS), z=248)
        parts.extend([bell, bell_rim])

        # Main trumpet tubing + 3 chrome piston valve casings + pearl caps
        with s3d.facets(6):
            leadpipe = s3d.at(s3d.material(s3d.cylinder("trumpet_leadpipe", 18, 180), *BRASS), x=22, z=240)
            tuning_loop = s3d.at(s3d.material(s3d.torus("trumpet_tuning_loop", 76, 14), *BRASS), x=-28, z=280, ry=90)
            valve_bar = s3d.at(s3d.material(s3d.box("trumpet_valve_bar", 64, 26, 96), *BRASS), x=22, z=260)
            parts.extend([leadpipe, tuning_loop, valve_bar])

            for i in range(3):
                vx = 4 + i * 18
                casing = s3d.at(s3d.material(s3d.cylinder(f"valve_casing_{i}", 16, 88), *CHROME), x=vx, y=-16, z=264)
                cap = s3d.at(s3d.material(s3d.cylinder(f"valve_cap_{i}", 14, 10), *PEARL), x=vx, y=-16, z=352)
                parts.extend([casing, cap])

            # Mouthpiece + bell brace reaching 420 mm
            mouthpiece = s3d.at(s3d.material(s3d.cone("trumpet_mouthpiece", 14, 28, d2=22), *CHROME), x=22, z=392)
            brace = s3d.at(s3d.material(s3d.box("trumpet_brace", 48, 12, 12), *BRASS), x=0, z=248)
            parts.extend([mouthpiece, brace])

    return s3d.assembly("hobby_trumpet_brass_stand", *parts)
