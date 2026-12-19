"""Round bedside white-noise sound machine with perforated grille and nightlight ring."""
import sand3d as s3d

WIDTH = 108
DEPTH = 108
HEIGHT = 48

PLASTIC = ("plastic", "#EFECE6")
FABRIC = ("fabric", "#C8C4BC")
LIGHT = ("light", "#FFB86C")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("nightlight_base_ring", 108, 10), *LIGHT),
            z=0,
        )
        body = s3d.at(
            s3d.material(s3d.cylinder("puck_body", 108, 38), *PLASTIC),
            z=10,
        )
        grille = s3d.at(
            s3d.material(s3d.cylinder("speaker_grille", 94, 10), *FABRIC),
            z=48,
        )
    return s3d.assembly("white_noise_puck", base_ring, body, grille)
