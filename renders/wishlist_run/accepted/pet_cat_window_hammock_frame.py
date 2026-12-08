"""Freestanding low tubular cat hammock lounge bed with oak A-frame rails and canvas sling."""
import sand3d as s3d

OAK = ("oak", "#B58352")
FABRIC = ("fabric", "#8C949C")


def build():
    parts = []
    # Oak A-frame side rails at x = +/-260 (spanning 560 mm total width)
    for side, sx in [("left", -260), ("right", 260)]:
        for leg, sy in [("front", -170), ("rear", 170)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"oak_leg_{side}_{leg}", 40, 40, 280), *OAK), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"oak_top_rail_{side}", 40, 380, 40), *OAK), x=sx, z=280))

    # Suspended canvas sling bed (z = 120..140)
    parts.append(s3d.at(s3d.material(s3d.box("canvas_sling", 480, 300, 20), *FABRIC), z=120))
    # Side tension straps connecting sling to oak rails
    for side, sx in [("left", -248), ("right", 248)]:
        for sy in (-120, 120):
            parts.append(s3d.at(s3d.material(s3d.box(f"strap_{side}_{sy}", 16, 24, 160), *OAK), x=sx, y=sy, z=120))

    return s3d.assembly("pet_cat_window_hammock_frame", *parts)
