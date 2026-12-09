"""Custom oak paddle draft tap handle seated on brass display ferrule with chalkboard insert."""
import sand3d as s3d

OAK = ("oak", "#946A42")
BRASS = ("brass", "#C49C42")
CHALK = ("painted_metal", "#24282C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_ferrule", 44, 36), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_stem", 18, 100), *BRASS), z=36))
    # Paddle blade seated on stem at z=120
    paddle = s3d.at(s3d.material(s3d.box("oak_paddle_blade", 68, 16, 120), *OAK), z=120)
    parts.append(paddle)
    # Inset chalkboard panel on front face (y = -8)
    chalk = s3d.at(s3d.material(s3d.box("chalkboard_insert", 48, 10, 84), *CHALK), y=-12, z=138)
    parts.append(chalk)
    return s3d.assembly("bar_tap_handle_paddle", *parts)
