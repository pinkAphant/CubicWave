"""Flamenco wooden cajon box drum beside a Spanish classical guitar on stand."""
import sand3d as s3d

BIRCH = ("birch", "#D8B482")
CEDAR = ("walnut", "#6E3E22")
DARK = ("walnut", "#2E1C12")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Spanish classical guitar on floor stand (left, x=-220)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("guitar_stand_base", 220, 24), *STEEL), x=-220, y=40, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guitar_stand_post", 28, 260), *STEEL), x=-220, y=40, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guitar_lower_bout", 340, 110), *CEDAR), x=-220, y=-20, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("guitar_upper_bout", 260, 100), *CEDAR), x=-220, y=-15, z=480))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_soundhole", 110, 16, 110), *DARK), x=-220, y=-76, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_bridge", 160, 20, 36), *DARK), x=-220, y=-78, z=300))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_neck", 48, 24, 340), *DARK), x=-220, y=-20, z=560))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_headstock", 84, 20, 160), *DARK), x=-220, y=-20, z=900))

    # Birch acoustic cajon box drum (right, x=+180)
    parts.append(s3d.at(s3d.material(s3d.box("cajon_body", 340, 340, 480), *BIRCH), x=180, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cajon_front_plate", 320, 24, 460), *DARK), x=180, y=-176, z=10))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cajon_sound_hole", 110, 16), *DARK), x=180, y=-184, z=240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cajon_stool_seat", 280, 60), *BIRCH), x=180, y=0, z=480))

    return s3d.assembly("wf_spanish_guitar_cajon_set", *parts)
