"""Seated chunky classic caramel teddy bear with crimson ribbon (240x210x310 mm)."""
import sand3d as s3d

CARAMEL = ("velvet", "#A86E3E")
CREAM = ("velvet", "#EBD8BA")
BLACK = ("glossy_plastic", "#1E2024")
TAN = ("velvet", "#C89B6A")
CRIMSON = ("velvet", "#C9342C")


def build():
    parts = []
    with s3d.facets(6):
        for sx in (-1, 1):
            leg = s3d.at(s3d.cylinder(f"forward_leg_{sx}", 64, 146), x=sx * 45, y=4, z=32, rx=-90)
            parts.append(s3d.material(leg, *CARAMEL))
            pad = s3d.at(s3d.sphere(f"stitched_paw_pad_{sx}", 26), x=sx * 45, y=122, z=48)
            parts.append(s3d.material(pad, *TAN))
            arm = s3d.at(s3d.cylinder(f"chubby_arm_{sx}", 52, 112), x=sx * 79, z=115)
            parts.append(s3d.material(arm, *CARAMEL))
            ear = s3d.at(s3d.cylinder(f"semicircular_ear_{sx}", 48, 18), x=sx * 52, z=290)
            parts.append(s3d.material(ear, *CARAMEL))
            eye = s3d.at(s3d.sphere(f"button_eye_{sx}", 18), x=sx * 27, y=52, z=258)
            parts.append(s3d.material(eye, *BLACK))
        torso = s3d.at(s3d.sphere("pear_torso", 246), z=20)
        parts.append(s3d.material(torso, *CARAMEL))
        head = s3d.at(s3d.sphere("round_head", 126), z=185)
        parts.append(s3d.material(head, *CARAMEL))
        muzzle = s3d.at(s3d.sphere("oval_snout_muzzle", 70), y=70, z=230)
        parts.append(s3d.material(muzzle, *CREAM))
        nose = s3d.at(s3d.sphere("button_nose", 22), y=91, z=235)
        parts.append(s3d.material(nose, *BLACK))
        # crimson neck ribbon bow
        for sx in (-1, 1):
            loop = s3d.at(s3d.sphere(f"bow_loop_{sx}", 38), x=sx * 26, y=82, z=166)
            parts.append(s3d.material(loop, *CRIMSON))
        knot = s3d.at(s3d.sphere("bow_knot", 28), y=88, z=166)
        parts.append(s3d.material(knot, *CRIMSON))
    return s3d.assembly("plush_bear_classic_teddy", *parts)
