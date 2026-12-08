"""Rolling multi-reflector surgical operating theater lamp."""
import sand3d as s3d

STEEL = ("brushed_steel", "#969CA2")
DARK = ("painted_metal", "#2A2E34")
LAMP = ("painted_metal", "#E4E2DA")
LIGHT = ("light", "#FFF8E4")


def build():
    parts = []
    with s3d.facets(8):
        for i, (cx, cy) in enumerate([(-220, -220), (220, -220), (-220, 220), (220, 220), (0, 0)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 60, 40), *DARK), x=cx, y=cy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 520, 520, 40), *STEEL), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("upright_column", 120, 120, 1920), *STEEL), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("boom_arm", 680, 80, 80), *STEEL), x=340, z=1920))
    parts.append(s3d.at(s3d.material(s3d.box("drop_arm", 80, 80, 220), *STEEL), x=640, z=1720))

    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_dish", 580, 120, d2=220), *LAMP), x=640, z=1600))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_pod", 110, 40), *LIGHT), x=640, z=1600))
        for i in range(4):
            import math
            ang = i * 1.5708
            px = 640 + round(170 * math.cos(ang))
            py = round(170 * math.sin(ang))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pod_{i}", 110, 40), *LIGHT), x=px, y=py, z=1600))

    return s3d.assembly("cryo_surgical_boom_lamp", *parts)
