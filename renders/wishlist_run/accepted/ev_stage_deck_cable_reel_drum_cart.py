"""ev_stage_deck_cable_reel_drum_cart — 860x720x1080 mm stage-hand cable reel drum cart.

A-frame `steel` (#3a4048) cart cradling a 500 mm flanged `painted_metal` (#e8b820)
snake-cable drum with crank handle, seated at z=0.
"""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
DRUM = ("painted_metal", "#E8B820")
CABLE = ("rubber", "#1E2024")
CRANK = ("chrome", "#C8CDD4")

W, D, H = 860, 720, 1080


def build():
    parts = []
    # A-frame side plates (x = +-420)
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(s3d.at(s3d.box(f"cart_side_{tag}", 24, 560, 620),
                                          x=sx * 418, z=0), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"cart_foot_{tag}", 24, 720, 40),
                                          x=sx * 418, z=0), *STEEL))
    # axle crossbar
    parts.append(s3d.material(s3d.at(s3d.box("axle_bar", 836, 60, 60), z=250), *STEEL))
    # flanged cable drum: flanges d=560, barrel d=420, axis along X
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("drum_flange_l", 560, 30),
                                          x=-250, z=560, ry=90), *DRUM))
        parts.append(s3d.material(s3d.at(s3d.cylinder("drum_flange_r", 560, 30),
                                          x=220, z=560, ry=90), *DRUM))
        parts.append(s3d.material(s3d.at(s3d.cylinder("drum_barrel", 420, 440),
                                          x=-220, z=560, ry=90), *CABLE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("drum_hub", 120, 500),
                                          x=-250, z=560, ry=90), *DRUM))
    # crank handle on +X flange
    parts.append(s3d.material(s3d.at(s3d.box("crank_arm", 20, 30, 160),
                                      x=260, z=560), *CRANK))
    parts.append(s3d.material(s3d.at(s3d.box("crank_grip", 60, 40, 40),
                                      x=290, z=700), *CRANK))
    return s3d.assembly("ev_stage_deck_cable_reel_drum_cart", *parts)
