"""Seated quirky patchwork teddy bear plushie (240x210x310 mm, z=0)."""
import sand3d as s3d

TEAL = ("velvet", "#458C8E")
MUSTARD = ("velvet", "#E0AC3F")
TERRA = ("velvet", "#CE6A4B")
OAT = ("velvet", "#EAE2D0")
BLACK = ("glossy_plastic", "#23262A")
CORAL = ("velvet", "#E67572")


def build():
    parts = []
    with s3d.facets(10):
        # legs forward (axis along Y), mismatched: left leg oatmeal, right leg terracotta
        for sx, name, mat in ((-1, "left_leg", OAT), (1, "right_leg", TERRA)):
            leg = s3d.at(s3d.cylinder(f"{name}_{sx}", 64, 140), x=sx * 45, y=4, z=32, rx=-90)
            parts.append(s3d.material(leg, *mat))
        torso = s3d.at(s3d.sphere("teal_torso", 206), z=20)
        parts.append(s3d.material(torso, *TEAL))
        head = s3d.at(s3d.sphere("mustard_head", 126), z=184)
        parts.append(s3d.material(head, *MUSTARD))
        # arms: left terracotta, right oatmeal
        for sx, name, mat in ((-1, "left_arm", TERRA), (1, "right_arm", OAT)):
            arm = s3d.at(s3d.cylinder(f"{name}_{sx}", 52, 110), x=sx * 79, z=115)
            parts.append(s3d.material(arm, *mat))
        for sx in (-1, 1):
            ear = s3d.at(s3d.sphere(f"ear_{sx}", 44), x=sx * 50, z=268)
            parts.append(s3d.material(ear, *MUSTARD))
            eye = s3d.at(s3d.cylinder(f"button_eye_{sx}", 26, 12), x=sx * 30, y=52, z=244, rx=90)
            parts.append(s3d.material(eye, *BLACK))
        muzzle = s3d.at(s3d.sphere("oat_muzzle", 50), y=76, z=212)
        parts.append(s3d.material(muzzle, *OAT))
        nose = s3d.at(s3d.sphere("nose", 18), y=96, z=224)
        parts.append(s3d.material(nose, *BLACK))
        heart = s3d.at(s3d.sphere("coral_heart_patch", 50), y=82, z=120)
        parts.append(s3d.material(heart, *CORAL))
    return s3d.assembly("plush_bear_patchwork", *parts)
