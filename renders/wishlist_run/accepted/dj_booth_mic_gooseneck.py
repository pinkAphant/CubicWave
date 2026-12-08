"""Weighted steel push-to-talk DJ desk mic base with flexible chrome gooseneck and mesh capsule."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
CHROME = ("chrome", "#B8C0C8")
MESH = ("steel", "#1E2024")
LED = ("light", "#FF3B30")

BASE_W = 136
BASE_D = 156
BASE_H = 24


def build():
    parts = []
    # Weighted steel base seated at z=0
    base = s3d.at(s3d.material(s3d.box("dj_mic_base", BASE_W, BASE_D, BASE_H), *STEEL), z=0)
    parts.append(base)

    # Gooseneck mount collar
    with s3d.facets(8):
        collar = s3d.at(s3d.material(s3d.cylinder("gooseneck_collar", 44, 28), *STEEL), x=0, y=24, z=BASE_H)
        parts.append(collar)

        # Flexible chrome gooseneck stem
        stem = s3d.at(s3d.material(s3d.cylinder("chrome_gooseneck", 14, 240), *CHROME), x=0, y=24, z=BASE_H + 28)
        parts.append(stem)

        # Articulated capsule head
        head_arm = s3d.at(s3d.material(s3d.box("capsule_arm", 24, 64, 16), *CHROME), x=0, y=12, z=BASE_H + 268)
        parts.append(head_arm)

        capsule = s3d.at(s3d.material(s3d.cylinder("mesh_capsule", 48, 72), *MESH), x=0, y=-44, z=BASE_H + 248, rx=90)
        parts.append(capsule)

        # Push-to-talk red LED indicator on base
        pt_led = s3d.at(s3d.material(s3d.box("ptt_led", 16, 16, 10), *LED), x=0, y=-56, z=BASE_H)
        parts.append(pt_led)

    return s3d.assembly("dj_booth_mic_gooseneck", *parts)
