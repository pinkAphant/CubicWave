"""Stylized low-poly graduation gear commencement podium with brass seal, twin mics, and reading lamp."""
import sand3d as s3d

OAK = ("oak", "#7E502C")
BRASS = ("brass", "#D4A83A")
STEEL = ("brushed_steel", "#383D43")
LAMP_LIGHT = ("light", "#FFE296")

WIDTH = 920
DEPTH = 720
HEIGHT = 1280


def build():
    parts = []
    # Classic fluted oak lectern base & column (y=+60 so front reaches -360, back +480)
    with s3d.facets(12):
        plinth = s3d.at(s3d.material(s3d.box("lectern_plinth", 620, 620, 80), *OAK), y=60, z=0)
        column = s3d.at(s3d.material(s3d.box("lectern_column", 320, 320, 960), *OAK), y=60, z=80)
        parts.extend([plinth, column])

        # Fluted front pilasters (y=60-320=-260..-100, embedded 4 mm into column front y=-100)
        for fx in (-120, 0, 120):
            flute = s3d.at(s3d.material(s3d.box(f"flute_{fx}", 48, 24, 880), *OAK), x=fx, y=-108, z=100)
            parts.append(flute)

        # Angled reading desk (920 x 320 x 60 at z=1040..1100)
        desk = s3d.at(s3d.material(s3d.box("reading_desk", WIDTH, 320, 60), *OAK), y=-200, z=1040)
        parts.append(desk)

        # Brass university seal medallion on front of column (y=-100..-124)
        seal = s3d.at(s3d.material(s3d.cylinder("brass_seal_medallion", 220, 24), *BRASS), y=-100, z=680, rx=90)
        parts.append(seal)

        # Twin gooseneck microphones (top at z=1280)
        for side, mx in [("left", -240), ("right", 240)]:
            mic_base = s3d.at(s3d.material(s3d.box(f"mic_base_{side}", 60, 60, 20), *STEEL), x=mx, y=-220, z=1100)
            mic_stem = s3d.at(s3d.material(s3d.box(f"mic_stem_{side}", 16, 16, 140), *STEEL), x=mx, y=-220, z=1120)
            mic_head = s3d.at(s3d.material(s3d.box(f"mic_head_{side}", 44, 44, 44), *STEEL), x=mx, y=-220, z=1236)
            parts.extend([mic_base, mic_stem, mic_head])

        # Brass reading lamp on rear-right of desk
        lamp_stem = s3d.at(s3d.material(s3d.box("lamp_stem", 24, 24, 120), *BRASS), x=320, y=-80, z=1100)
        lamp_head = s3d.at(s3d.material(s3d.box("lamp_head", 140, 80, 40), *LAMP_LIGHT), x=320, y=-120, z=1220)
        parts.extend([lamp_stem, lamp_head])

    return s3d.assembly("ev_graduation_gear_commencement_podium", *parts)
