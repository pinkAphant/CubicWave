"""Stylized low-poly conductor's score stand with twin goose-neck lights."""
import sand3d as s3d

STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FFE8A0")

WIDTH = 720
DEPTH = 540
HEIGHT = 1260


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_column_base", 420, 48), *STEEL), z=0)
        column = s3d.at(s3d.material(s3d.cylinder("weighted_column", 110, 1020), *STEEL), z=48)
        parts.extend([base, column])

    # Angled perforated conductor's score stand (720 x 240 x 24 at z=1068..1260)
    desk = s3d.at(s3d.material(s3d.box("conductor_score_desk", 720, 240, 24), *STEEL), z=1068, rx=-22)
    parts.append(desk)

    # Twin goose-neck lights reaching z=1260
    with s3d.facets(8):
        for side, lx in [("left", -240), ("right", 240)]:
            neck = s3d.at(s3d.material(s3d.cylinder(f"gooseneck_{side}", 24, 160), *STEEL), x=lx, y=60, z=1080)
            head = s3d.at(s3d.material(s3d.cylinder(f"light_head_{side}", 64, 48), *LIGHT), x=lx, y=40, z=1212)
            parts.extend([neck, head])

    return s3d.assembly("ev_stage_deck_music_director_lectern", *parts)
