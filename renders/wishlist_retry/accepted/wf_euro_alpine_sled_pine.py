"""Vintage wooden Davos runner sled decked with pine boughs and brass bells."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
PINE = ("leaf", "#2A5832")
BRASS = ("brass", "#D8A84E")
RED = ("painted_metal", "#B82E2E")


def build():
    parts = []
    # Two steam-bent oak runners at z=0..32
    for side, sx in [("left", -220), ("right", 220)]:
        runner = s3d.at(
            s3d.material(s3d.box(f"runner_{side}", 32, 1080, 32), *OAK),
            x=sx,
            y=0,
            z=0,
        )
        parts.append(runner)

    # Slatted oak deck at z=32..68
    deck = s3d.at(
        s3d.material(s3d.box("sled_deck", 480, 960, 36), *OAK),
        y=0,
        z=32,
    )
    parts.append(deck)

    # Carved oak front nose bow at y=+480, z=68..420
    bow = s3d.at(
        s3d.material(s3d.box("front_bow", 480, 36, 352), *OAK),
        y=480,
        z=68,
    )
    parts.append(bow)

    # Rear backrest at y=-440, z=68..260
    backrest = s3d.at(
        s3d.material(s3d.box("rear_backrest", 440, 32, 192), *OAK),
        y=-440,
        z=68,
    )
    parts.append(backrest)

    # Pine bough wreath on front bow
    with s3d.facets(8):
        wreath = s3d.at(
            s3d.material(s3d.torus("pine_wreath", 220, 36), *PINE),
            y=460,
            z=240,
            rx=90,
        )
        parts.append(wreath)

    # Two brass bells on front bow
    with s3d.facets(6):
        for side, sx in [("left", -120), ("right", 120)]:
            bell = s3d.at(
                s3d.material(s3d.cone(f"brass_bell_{side}", 64, 72, d2=24), *BRASS),
                x=sx,
                y=450,
                z=140,
            )
            parts.append(bell)

    return s3d.assembly("wf_euro_alpine_sled_pine", *parts)
