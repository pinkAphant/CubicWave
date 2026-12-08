"""Tabletop oak pegboard organizer with brass hooks and mini catch shelf."""
import sand3d as s3d

OAK = ("oak", "#B88A56")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Two slotted feet at z=0..24
    for side, fx in [("left", -105), ("right", 105)]:
        foot = s3d.at(s3d.box(f"pegboard_foot_{side}", 50, 42, 24), x=fx, y=0, z=0)
        parts.append(s3d.material(foot, *OAK))

    # Perforated oak pegboard panel (260 x 16 x 141 at z=24..165)
    panel = s3d.at(s3d.box("pegboard_panel", 260, 16, 141), x=0, y=13, z=24)
    parts.append(s3d.material(panel, *OAK))

    # Four brass hooks protruding forward (-Y)
    for i, hx in enumerate([-75, -25, 25, 75]):
        hook = s3d.at(s3d.box(f"brass_hook_{i}", 12, 26, 12), x=hx, y=-6, z=95)
        parts.append(s3d.material(hook, *BRASS))

    # Mini catch shelf at bottom front (y=-20..+5, z=24..40)
    shelf = s3d.at(s3d.box("catch_shelf", 220, 25, 16), x=0, y=-7, z=24)
    parts.append(s3d.material(shelf, *OAK))

    return s3d.assembly("key_jewelry_pegboard", *parts)
