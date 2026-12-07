"""Long hallway woven runner rug with fringe (2200x760x14 mm)."""
import sand3d as s3d

BORDER = ("fabric", "#6D2932")
CENTER = ("fabric", "#E0D5C1")
FRINGE = ("fabric", "#D9CDB8")


def build():
    parts = []
    # Burgundy border base (2080 long; fringe completes the 2200)
    base = s3d.material(s3d.box("rug_base", 2096, 760, 10), *BORDER)
    base = s3d.at(base, z=0)
    base = s3d.chamfer(base, 5)
    parts.append(base)
    # Cream center strip, stepped off the base floor (non-coplanar)
    center = s3d.material(s3d.box("cream_center", 2080, 520, 12), *CENTER)
    center = s3d.at(center, z=2)
    parts.append(center)
    # Diamond motif inlays on the border strips
    for i, lx in enumerate((-450, 450)):
        for j, ly in enumerate((-320, 320)):
            dia = s3d.material(s3d.extrude(
                "diamond_%d_%d" % (i, j),
                s3d.poly([(0, 55), (75, 0), (0, -55), (-75, 0)]), 10), *BORDER)
            dia = s3d.at(dia, x=lx, y=ly, z=4)
            parts.append(dia)
    # Fringe tabs along +/-X ends, embedded into the body
    for end, ex in (("neg", -1069), ("pos", 1069)):
        for i, ly in enumerate((-240, 0, 240)):
            tab = s3d.material(s3d.box("fringe_%s_%d" % (end, i), 62, 90, 10), *FRINGE)
            tab = s3d.at(tab, x=ex, y=ly, z=2)
            parts.append(tab)
    return s3d.assembly("rug_hallway_runner", *parts)
