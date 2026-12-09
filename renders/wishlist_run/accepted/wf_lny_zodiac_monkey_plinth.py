"""Lunar New Year zodiac monkey statue seated on a stone plinth (400x440x880 mm)."""
import sand3d as s3d

PLINTH = ("rock", "#6E7075")
BRASS = ("brass", "#C9953E")
PEACH = ("glossy_plastic", "#E87A8E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("stone_plinth", 320, 320, 180), *PLINTH), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("monkey_body", 220), *BRASS), z=180))
        parts.append(s3d.at(s3d.material(s3d.sphere("monkey_head", 150), *BRASS), z=400))
        parts.append(s3d.at(s3d.material(s3d.sphere("monkey_ear_l", 60), *BRASS), x=-75, z=470))
        parts.append(s3d.at(s3d.material(s3d.sphere("monkey_ear_r", 60), *BRASS), x=75, z=470))
        parts.append(s3d.at(s3d.material(s3d.sphere("auspicious_peach", 110), *PEACH), y=-130, z=300))
        parts.append(s3d.at(s3d.material(s3d.torus("curled_tail", 160, 30), *BRASS), y=120, z=280, rx=90))
    return s3d.assembly("wf_lny_zodiac_monkey_plinth", *parts)
