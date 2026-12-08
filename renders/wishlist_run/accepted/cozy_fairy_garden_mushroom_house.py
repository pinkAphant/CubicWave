"""Whimsical spotted toadstool mushroom fairy cottage."""
import sand3d as s3d

CAP_RED = ("ceramic", "#D42626")
CAP_WHITE = ("ceramic", "#F6F6F2")
STEM = ("ceramic", "#F4EFE4")
OAK = ("oak", "#8C522B")
GLOW = ("light", "#FFE169")


def build():
    parts = []
    with s3d.facets(12):
        # Sculpted ceramic stem walls (hollowed cavity)
        stem_outer = s3d.at(
            s3d.material(s3d.cylinder("mushroom_stem", 124, 128), *STEM),
            z=0,
        )
        stem_cav = s3d.at(
            s3d.cylinder("mushroom_stem_cav", 96, 104),
            z=12,
        )
        stem = s3d.cut(stem_outer, stem_cav)
        parts.append(stem)

        # Oak arched door (recessed into front -Y)
        door = s3d.at(
            s3d.material(s3d.box("oak_arched_door", 44, 16, 68), *OAK),
            x=0,
            y=-60,
            z=12,
        )
        parts.append(door)

        # Glowing windows on +/-X sides
        for side, wx in [("left", -60), ("right", 60)]:
            win = s3d.at(
                s3d.material(s3d.box(f"glow_window_{side}", 16, 32, 32), *GLOW),
                x=wx,
                y=0,
                z=56,
            )
            parts.append(win)

        # Wide red spotted cap roof
        cap = s3d.at(
            s3d.material(s3d.cone("mushroom_cap", 210, 132, d2=24), *CAP_RED),
            z=128,
        )
        parts.append(cap)

        # White ceramic spots on cap
        spots = [
            (0, -48, 168),
            (-48, 18, 168),
            (48, 18, 168),
            (0, 48, 168),
        ]
        for idx, (sx, sy, sz) in enumerate(spots, 1):
            spot = s3d.at(
                s3d.material(s3d.sphere(f"cap_spot_{idx}", 24), *CAP_WHITE),
                x=sx,
                y=sy,
                z=sz,
            )
            parts.append(spot)

    return s3d.assembly("cozy_fairy_garden_mushroom_house", *parts)
