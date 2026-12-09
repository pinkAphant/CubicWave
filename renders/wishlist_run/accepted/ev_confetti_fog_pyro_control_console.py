"""Armored pyro control console with 16 cue buttons and safety shield."""
import sand3d as s3d

ARMOR = ("painted_metal", "#24282E")
STEEL = ("steel", "#383E46")
RED = ("light", "#E02820")
GREEN = ("light", "#28E058")
GLASS = ("glass", "#D8EEF4")

WIDTH = 740
DEPTH = 580
HEIGHT = 960


def build():
    parts = []
    # X-stand legs seated at z=0
    for sx in (-320, 320):
        for sy in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 740), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 680, 520, 24), *ARMOR), z=220))

    # Armored firing desk
    desk = s3d.at(s3d.material(s3d.box("firing_desk", WIDTH, DEPTH, 120), *ARMOR), z=740)
    parts.append(desk)

    # Safety shield glass on front
    parts.append(s3d.at(s3d.material(s3d.box("safety_shield", 680, 16, 100), *GLASS), y=-282, z=860))

    # 16 cue buttons (4x4) + 2 armed key-switches + red master light
    with s3d.facets(8):
        for bx in range(-240, 241, 160):
            for by in range(-140, 141, 90):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cue_btn_{bx}_{by}", 32, 18), *RED), x=bx, y=by, z=860))
        for kx in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"key_switch_{kx}", 44, 44, 36), *GREEN), x=kx, y=180, z=860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("master_armed_light", 48, 24), *RED), x=0, y=220, z=860))

    return s3d.assembly("ev_confetti_fog_pyro_control_console", *parts)
