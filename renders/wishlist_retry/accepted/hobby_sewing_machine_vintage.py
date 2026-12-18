"""Retro mint-green cast-iron sewing machine (420x190x310 mm)."""
import sand3d as s3d

MINT = ("painted_metal", "#52B89A")
CHROME = ("chrome", "#DCE2E8")
RED = ("plastic", "#D42626")


def build():
    parts = []
    # Flatbed base (420 x 190 x 44)
    parts.append(s3d.at(s3d.material(s3d.box("machine_bed", 420, 190, 44), *MINT), z=0))
    # Right column + curved arm + left head
    parts.append(s3d.at(s3d.material(s3d.box("sewing_column_right", 64, 110, 216), *MINT), x=150, z=44))
    parts.append(s3d.at(s3d.material(s3d.box("sewing_arm", 340, 96, 64), *MINT), x=10, z=246))
    parts.append(s3d.at(s3d.material(s3d.box("sewing_head", 76, 104, 110), *MINT), x=-156, z=156))
    # Chrome handwheel on right side (reaches x=+210)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("handwheel", 96, 28), *CHROME), x=182, z=160, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("thread_spool", 28, 48), *RED), x=60, y=0, z=310))
    # Needle bar + presser foot
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("needle_bar", 10, 100), *CHROME), x=-156, y=-20, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("presser_foot", 24, 36, 10), *CHROME), x=-156, y=-20, z=44))
    asm = s3d.assembly("hobby_sewing_machine_vintage", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
