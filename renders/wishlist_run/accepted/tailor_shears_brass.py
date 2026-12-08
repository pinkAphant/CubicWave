"""Heavy-duty brass-handled tailor's shears lying flat at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D6B04A")
CHROME = ("chrome", "#DCE2E8")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Two offset sculpted brass finger loops at -Y end (y=-100..-30)
    with s3d.facets(8):
        for side, sx in [("left", -22), ("right", 22)]:
            loop = s3d.at(
                s3d.material(s3d.torus(f"brass_finger_loop_{side}", 42, 10), *BRASS),
                x=sx,
                y=-78,
                z=0,
            )
            parts.append(loop)

    # Center pivot screw at y=-30
    with s3d.facets(8):
        pivot = s3d.at(
            s3d.material(s3d.cylinder("pivot_screw", 16, 16), *STEEL),
            y=-30,
            z=0,
        )
        parts.append(pivot)

    # Two tapered chrome blades extending from y=-30 to y=+125
    for side, sx, ang in [("left", -10, -4), ("right", 10, 4)]:
        blade = s3d.at(
            s3d.material(s3d.box(f"chrome_blade_{side}", 16, 155, 10), *CHROME),
            x=sx,
            y=47,
            z=3,
            rz=ang,
        )
        parts.append(blade)

    return s3d.assembly("tailor_shears_brass", *parts)
