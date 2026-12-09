"""Twisted 1950s chrome wraparound car bumper with one bent corner."""
import sand3d as s3d

CHROME = ("chrome", "#B8C0C6")
RUST = ("steel", "#6E4028")


def build():
    parts = []
    # Main wraparound chrome bumper bar (1840 x 280 x 110 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("bumper_main_bar", 1840, 110, 110), *CHROME), y=-85, z=0))
    # Twin bumperettes projecting forward to y=+195 (total Y = 280 mm)
    parts.append(s3d.at(s3d.material(s3d.box("bumperette_left", 140, 110, 140), *CHROME), x=-620, y=25, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bumperette_right", 140, 110, 140), *CHROME), x=620, y=25, z=0))
    # Bent corner wing on +X end (z=110..220)
    parts.append(s3d.at(s3d.material(s3d.box("bent_corner_wing", 110, 220, 110), *CHROME), x=865, y=20, z=110))
    # Rust blotches on bumperette bases
    parts.append(s3d.at(s3d.material(s3d.box("rust_blotch_l", 120, 110, 24), *RUST), x=-620, y=25, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rust_blotch_r", 120, 110, 24), *RUST), x=620, y=25, z=0))
    return s3d.assembly("junkyard_bent_chrome_bumper", *parts)
