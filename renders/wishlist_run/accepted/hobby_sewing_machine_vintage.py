"""Retro mint-green cast-iron sewing machine with chrome wheel and red spool."""
import sand3d as s3d

MINT = ("painted_metal", "#52B89A")
CHROME = ("chrome", "#DCE2E8")
RED = ("plastic", "#D42626")
BLACK = ("plastic", "#22252A")

WIDTH = 420
DEPTH = 190
HEIGHT = 310


def build():
    parts = []
    # Flatbed base (420 x 190 x 48 at z=0..48)
    bed = s3d.at(s3d.material(s3d.box("sewing_flatbed", WIDTH, DEPTH, 48), *MINT), z=0)
    parts.append(bed)

    # Right vertical column & curved arm (z=48..260)
    col = s3d.at(s3d.material(s3d.box("sewing_column", 96, 140, 212), *MINT), x=158, z=48)
    arm = s3d.at(s3d.material(s3d.box("sewing_arm", 380, 110, 76), *MINT), x=10, z=210)
    head = s3d.at(s3d.material(s3d.box("sewing_head", 92, 110, 100), *MINT), x=-164, z=160)
    parts.extend([col, arm, head])

    # Chrome handwheel on right side (x=+210)
    with s3d.facets(8):
        wheel = s3d.at(
            s3d.material(s3d.cylinder("chrome_handwheel", 110, 24), *CHROME),
            x=194, y=0, z=154, ry=90,
        )
        parts.append(wheel)

    # Needle bar, presser foot, and red thread spool on top
    with s3d.facets(6):
        needle_bar = s3d.at(
            s3d.material(s3d.cylinder("needle_bar", 12, 110), *CHROME),
            x=-164, y=-10, z=56,
        )
        spool = s3d.at(
            s3d.material(s3d.cylinder("thread_spool", 32, 48), *RED),
            x=100, y=0, z=286,
        )
        parts.extend([needle_bar, spool])

    presser = s3d.at(s3d.material(s3d.box("presser_foot", 28, 36, 14), *CHROME), x=-164, y=-10, z=48)
    parts.append(presser)

    return s3d.assembly("hobby_sewing_machine_vintage", *parts)
