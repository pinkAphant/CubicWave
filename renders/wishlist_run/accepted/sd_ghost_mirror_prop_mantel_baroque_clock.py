"""Haunted baroque mantel clock with gothic steeple, Roman dial, and brass pendulum."""
import sand3d as s3d

WALNUT = ("walnut", "#36221A")
CERAMIC = ("ceramic", "#E6DEC8")
GLASS = ("glass", "#C8D8E0")
BRASS = ("brass", "#C99838")

WIDTH = 540
DEPTH = 180
HEIGHT = 680


def build():
    parts = []
    # Gothic walnut steeple case (540 x 180 x 680)
    parts.append(s3d.at(s3d.material(s3d.box("clock_plinth", 540, 180, 48), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("clock_body", 420, 160, 420), *WALNUT), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clock_pediment", 460, 170, 56), *WALNUT), z=468))
    parts.append(s3d.at(s3d.material(s3d.box("clock_steeple", 220, 140, 156), *WALNUT), z=524))
    parts.append(s3d.at(s3d.material(s3d.wedge("clock_spire", 180, 140, 100, top=20), *WALNUT), z=680 - 100))

    # Ceramic Roman dial + glass bezel on front (-Y)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("roman_dial", 220, 24), *CERAMIC), y=-76, z=320, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("dial_bezel", 230, 20), *BRASS), y=-88, z=320, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_glass", 210, 10), *GLASS), y=-96, z=320, rx=90))

    # Brass pendulum bob visible in lower window
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pendulum_rod", 16, 180), *BRASS), y=-84, z=180))
        parts.append(s3d.at(s3d.material(s3d.sphere("pendulum_bob", 72), *BRASS), y=-84, z=110))

    return s3d.assembly("sd_ghost_mirror_prop_mantel_baroque_clock", *parts)
