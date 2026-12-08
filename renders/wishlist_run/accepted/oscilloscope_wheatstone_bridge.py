"""Laboratory Wheatstone resistance bridge box with walnut case, galvanometer dial, and brass switches."""
import sand3d as s3d

WALNUT = ("walnut", "#6E462A")
GLASS = ("glass", "#D8E4DC")
BRASS = ("brass", "#C49A42")
DARK = ("painted_metal", "#22252A")
FACE = ("ceramic", "#F2EFE6")

WIDTH = 280
DEPTH = 210
HEIGHT = 130


def build():
    parts = []
    # Walnut base box (280 x 210 x 110)
    box_outer = s3d.at(
        s3d.material(s3d.box("bridge_walnut_box", WIDTH, DEPTH, 110), *WALNUT),
        z=0,
    )
    parts.append(box_outer)

    # Recessed glass galvanometer dial on top
    bezel = s3d.at(
        s3d.material(s3d.box("galvo_bezel", 140, 110, 14), *BRASS),
        x=-35,
        y=10,
        z=110,
    )
    dial_face = s3d.at(
        s3d.material(s3d.box("galvo_dial_face", 120, 90, 10), *FACE),
        x=-35,
        y=10,
        z=116,
    )
    glass_cover = s3d.at(
        s3d.material(s3d.box("galvo_glass_cover", 128, 98, 10), *GLASS),
        x=-35,
        y=10,
        z=120,
    )
    parts.extend([bezel, dial_face, glass_cover])

    # Brass ratio switches and knurled terminals on front face (y = -105)
    with s3d.facets(12):
        for i, sx in enumerate([-90, -45, 0, 45]):
            sw = s3d.at(
                s3d.material(s3d.box(f"ratio_switch_{i}", 22, 16, 28), *BRASS),
                x=sx,
                y=-102,
                z=36,
            )
            parts.append(sw)
        for i, tx in enumerate([75, 115]):
            term = s3d.at(
                s3d.material(s3d.cylinder(f"knurled_terminal_{i}", 24, 22), *BRASS),
                x=tx,
                y=-94,
                z=55,
                rx=90,
            )
            parts.append(term)

    return s3d.assembly("oscilloscope_wheatstone_bridge", *parts)
