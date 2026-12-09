"""Armored bunker gatehouse intercom call-post with hooded speaker grille and PTT button."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
RED = ("painted_metal", "#B82E26")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_flange", 420, 40), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe_post", 110, 1240), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("speaker_box", 260, 200), *RED), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("speaker_hood", 280, 24), *RED), z=1456))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ptt_button", 48, 24), *BRASS), x=0, y=-124, z=1360, rx=90))
    return s3d.assembly("security_intercom_post", *parts)
