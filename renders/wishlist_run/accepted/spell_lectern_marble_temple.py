"""Marble Sanctuary Pulpit 740x600x1320 mm seated at z=0: fluted white marble column with Corinthian cap, brass scroll lip, and crimson velvet drape."""
import sand3d as s3d

MARBLE = ("marble", "#E8E4DA")
BRASS = ("brass", "#D8A84E")
VELVET = ("velvet", "#8C1D2C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth", 420, 80), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column", 240, 960), *MARBLE), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital", 380, 90), *MARBLE), z=1040))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lectern_top", 520, 60), *MARBLE), z=1130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_lip", 540, 30), *BRASS), z=1190))
    # fluted ribs on column
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 24, 24, 900), *MARBLE),
                            x=0, y=-118, z=100, rz=i * 60))
    # crimson velvet drape down the front
    parts.append(s3d.at(s3d.material(s3d.box("velvet_drape", 340, 24, 900), *VELVET), y=-130, z=120))
    return s3d.assembly("spell_lectern_marble_temple", *parts)
