"""Baroque winged-skull headstone with faceted skull relief and moss curb."""
import sand3d as s3d

ROCK = ("rock", "#5A5D60")
CONCRETE = ("concrete", "#888A86")
MOSS = ("moss", "#456334")

WIDTH = 620
DEPTH = 180
HEIGHT = 940


def build():
    parts = []
    # Wide scroll-shouldered rock slab seated at z=0
    slab = s3d.at(
        s3d.material(s3d.box("headstone_slab", 520, 120, 820), *ROCK),
        x=0,
        y=20,
        z=0,
    )
    crown = s3d.at(
        s3d.material(s3d.wedge("headstone_crown", 520, 120, 120, top=20), *ROCK),
        x=0,
        y=20,
        z=820,
    )
    parts.extend([slab, crown])

    # Protruding faceted skull relief on front (-Y)
    with s3d.facets(8):
        skull = s3d.at(
            s3d.material(s3d.sphere("skull_relief", 150), *CONCRETE),
            x=0,
            y=-52,
            z=560,
        )
        jaw = s3d.at(
            s3d.material(s3d.box("skull_jaw", 84, 44, 56), *CONCRETE),
            x=0,
            y=-64,
            z=500,
        )
        parts.extend([skull, jaw])

    # Angled wing ribs flanking the skull relief
    for side, wx in [("left", -145), ("right", 145)]:
        for i in range(3):
            rib = s3d.at(
                s3d.material(s3d.box(f"wing_rib_{side}_{i}", 110, 28, 22), *ROCK),
                x=wx,
                y=-48,
                z=580 + i * 34,
                ry=-22 if wx < 0 else 22,
            )
            parts.append(rib)

    # Low moss curb at z=0
    curb = s3d.at(
        s3d.material(s3d.box("moss_curb", WIDTH, DEPTH, 48), *MOSS),
        x=0,
        y=0,
        z=0,
    )
    parts.append(curb)

    return s3d.assembly("sd_tombstone_winged_skull_tablet", *parts)
