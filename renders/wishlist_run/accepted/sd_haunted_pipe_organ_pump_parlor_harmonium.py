"""Antique parlor pump organ with fretwork gallery, stained glass, and treadles."""
import sand3d as s3d

OAK = ("oak", "#4E3222")
GLASS = ("glass", "#6EA8C8")
FABRIC = ("fabric", "#801822")
CANDLE = ("light", "#FF9828")
IVORY = ("ceramic", "#F2ECE0")


def build():
    parts = []
    # Oak base cabinet (1120 x 560 x 860)
    parts.append(s3d.at(s3d.material(s3d.box("organ_base", 1120, 560, 860), *OAK), z=0))
    # Hinged key cover & keyboard
    parts.append(s3d.at(s3d.material(s3d.box("key_cover", 1080, 180, 24), *OAK), y=-260, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("keyboard", 960, 120, 24), *IVORY), y=-220, z=760))
    # Twin carpet foot treadles
    for tx in (-240, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"treadle_{tx}", 220, 280, 24), *FABRIC), x=tx, y=-340, z=0))
    # Fretwork upper gallery with twin stained glass panels (z=860..1480)
    parts.append(s3d.at(s3d.material(s3d.box("gallery_post_l", 48, 48, 620), *OAK), x=-520, y=240, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("gallery_post_r", 48, 48, 620), *OAK), x=520, y=240, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("gallery_crown", 1120, 120, 48), *OAK), y=240, z=1432))
    parts.append(s3d.at(s3d.material(s3d.box("stained_glass_l", 420, 16, 480), *GLASS), x=-260, y=240, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("stained_glass_r", 420, 16, 480), *GLASS), x=260, y=240, z=900))
    # Candle sconces
    with s3d.facets(6):
        for cx in (-480, 480):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{cx}", 24, 120), *CANDLE), x=cx, y=-120, z=860))
    return s3d.assembly("sd_haunted_pipe_organ_pump_parlor_harmonium", *parts)
