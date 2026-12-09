"""Carved brass elephant diya holder with 5-wick lotus oil bowl."""
import sand3d as s3d

BRASS = ("brass", "#C9983E")
BRASS_DK = ("brass", "#9C722B")
FLAME = ("light", "#FFB838")


def build():
    parts = []
    # Four striding elephant legs (240 x 320 mm footprint)
    with s3d.facets(8):
        for lx in (-88, 88):
            for ly in (-118, 118):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"elephant_leg_{lx}_{ly}", 48, 148), *BRASS), x=lx, y=ly, z=0))

    # Plump elephant body + saddle blanket
    parts.append(s3d.at(s3d.material(s3d.box("elephant_body", 196, 272, 128), *BRASS), z=132))
    parts.append(s3d.at(s3d.material(s3d.box("saddle_blanket", 216, 156, 22), *BRASS_DK), z=252))

    # Elephant head, trunk curling forward, tusks, ears
    parts.append(s3d.at(s3d.material(s3d.box("elephant_head", 136, 108, 116), *BRASS), y=-152, z=176))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("elephant_trunk", 42, 156), *BRASS), y=-196, z=184, rx=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elephant_tusk_l", 18, 72), *BRASS_DK), x=-42, y=-196, z=176, rx=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elephant_tusk_r", 18, 72), *BRASS_DK), x=42, y=-196, z=176, rx=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elephant_ear_l", 76, 16), *BRASS_DK), x=-74, y=-136, z=186, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elephant_ear_r", 76, 16), *BRASS_DK), x=74, y=-136, z=186, ry=90))

    # 5-wick lotus oil bowl on saddle
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lotus_bowl", 118, 42), *BRASS_DK), z=274))
        for dx, dy in ((-32, 0), (32, 0), (0, -32), (0, 32), (0, 0)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"diya_flame_{dx}_{dy}", 16, 24), *FLAME), x=dx, y=dy, z=316))

    return s3d.assembly("wf_diwali_elephant_diya_stand", *parts)
