"""Stainless 3-arm tripod waist-high event turnstile with green/red entry indicator."""
import sand3d as s3d

STEEL = ("steel", "#C8D0D8")
DARK_STEEL = ("steel", "#3A4048")
GREEN = ("light", "#40E880")
RED = ("light", "#E84040")


def build():
    parts = []
    with s3d.facets(12):
        # Central pedestal column (z=0..920)
        parts.append(s3d.at(s3d.material(s3d.cylinder("turnstile_pedestal", 220, 920), *STEEL), x=0, y=0, z=0))
        # 3-arm tripod waist-high turnstile arms (z=820..860)
        parts.append(s3d.at(s3d.material(s3d.cylinder("turnstile_arm_1", 44, 480), *STEEL), x=0, y=0, z=840, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turnstile_arm_2", 44, 480), *STEEL), x=0, y=0, z=840, ry=90, rz=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turnstile_arm_3", 44, 480), *STEEL), x=0, y=0, z=840, ry=90, rz=240))
        # Entry indicator panel on pedestal (z=620..780)
        parts.append(s3d.at(s3d.material(s3d.box("turnstile_indicator", 140, 40, 160), *DARK_STEEL), x=0, y=-120, z=620))
        parts.append(s3d.at(s3d.material(s3d.box("turnstile_green_led", 48, 16, 48), *GREEN), x=-32, y=-142, z=700))
        parts.append(s3d.at(s3d.material(s3d.box("turnstile_red_led", 48, 16, 48), *RED), x=32, y=-142, z=700))
    return s3d.assembly("ev_crowd_barricade_festival_turnstile_gate", *parts)
