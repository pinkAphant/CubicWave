"""Tortoiseshell reading glasses resting open on a carved oak nose-bridge stand."""
import sand3d as s3d

TORTOISE = ("plastic", "#7A4422")
OAK = ("oak", "#9A6E40")

WIDTH = 138
DEPTH = 56
HEIGHT = 62


def build():
    parts = []
    # Carved oak nose-bridge stand seated at z=0
    stand_base = s3d.at(
        s3d.material(s3d.box("oak_stand_base", 48, 32, 10), *OAK),
        x=0,
        y=0,
        z=0,
    )
    stand_saddle = s3d.at(
        s3d.material(s3d.box("oak_stand_saddle", 28, 24, 22), *OAK),
        x=0,
        y=0,
        z=10,
    )
    parts.extend([stand_base, stand_saddle])

    # Tortoiseshell rectangular reading glasses resting on the stand saddle
    for side, sx in [("left", -1), ("right", 1)]:
        rim = s3d.at(
            s3d.material(s3d.box(f"tortoise_rim_{side}", 56, 10, 42), *TORTOISE),
            x=sx * 36,
            y=-12,
            z=20,
        )
        temple = s3d.at(
            s3d.material(s3d.box(f"tortoise_temple_{side}", 10, 44, 10), *TORTOISE),
            x=sx * 64,
            y=4,
            z=38,
        )
        parts.extend([rim, temple])

    bridge = s3d.at(
        s3d.material(s3d.box("tortoise_bridge", 20, 10, 10), *TORTOISE),
        x=0,
        y=-12,
        z=44,
    )
    parts.append(bridge)

    return s3d.assembly("glasses_tortoise_stand", *parts)
