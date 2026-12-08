"""Crypt Funeral Urn Alcove 760x420x1340 mm seated at z=0: arched stone niche housing two fluted ceramic ash urns and a burning vigil candle."""
import sand3d as s3d

WIDTH = 760
DEPTH = 420
HEIGHT = 1340

ROCK = ("rock", "#6E7276")
CERAMIC = ("ceramic", "#78746C")
FLAME = ("light", "#FF9828")


def build():
    parts = []
    # Arched stone niche: side jambs + lintel + crown pediment
    left_jamb = s3d.at(s3d.material(s3d.box("alcove_left_jamb", 140, DEPTH, 1020), *ROCK), x=-310, z=0)
    right_jamb = s3d.at(s3d.material(s3d.box("alcove_right_jamb", 140, DEPTH, 1020), *ROCK), x=310, z=0)
    lintel = s3d.at(s3d.material(s3d.box("alcove_lintel", WIDTH, DEPTH, 120), *ROCK), z=1020)
    pediment = s3d.at(s3d.material(s3d.wedge("alcove_pediment", 760, DEPTH, 200), *ROCK), z=1140)
    back_wall = s3d.at(s3d.material(s3d.box("alcove_back_wall", 480, 60, 1020), *ROCK), y=180, z=0)
    shelf = s3d.at(s3d.material(s3d.box("alcove_shelf", 480, 360, 40), *ROCK), y=-30, z=0)
    parts.extend([left_jamb, right_jamb, lintel, pediment, back_wall, shelf])

    # Two fluted ceramic ash urns seated on shelf (z=40..440)
    with s3d.facets(10):
        for idx, ux in enumerate((-120, 120)):
            u_base = s3d.at(s3d.material(s3d.cylinder(f"urn_{idx}_base", 140, 30), *CERAMIC), x=ux, y=-40, z=40)
            u_body = s3d.at(s3d.material(s3d.cylinder(f"urn_{idx}_body", 180, 260), *CERAMIC), x=ux, y=-40, z=70)
            u_neck = s3d.at(s3d.material(s3d.cylinder(f"urn_{idx}_neck", 110, 60), *CERAMIC), x=ux, y=-40, z=330)
            u_lid = s3d.at(s3d.material(s3d.cone(f"urn_{idx}_lid", 130, 50, d2=40), *CERAMIC), x=ux, y=-40, z=390)
            parts.extend([u_base, u_body, u_neck, u_lid])

        # Burning vigil candle in front of urns
        candle = s3d.at(s3d.material(s3d.cylinder("vigil_candle", 44, 160), *CERAMIC), y=-160, z=40)
        flame = s3d.at(s3d.material(s3d.cone("vigil_flame", 28, 56, d2=4), *FLAME), y=-160, z=200)
        parts.extend([candle, flame])

    return s3d.assembly("crypt_urn_alcove_niche", *parts)
