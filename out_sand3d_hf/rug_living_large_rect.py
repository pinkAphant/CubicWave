"""Large rectangular woven living-room area rug with medallion (2400x1700x14 mm)."""
import sand3d as s3d

BORDER = ("fabric", "#8F3E32")
FIELD = ("fabric", "#DFD3BC")
MED = ("fabric", "#2C3E52")
FRINGE = ("fabric", "#E6DBC6")


def build():
    parts = []
    # Terracotta outer border frame (2280 long; fringe completes the 2400)
    base = s3d.material(s3d.box("rug_border", 2280, 1700, 14), *BORDER)
    base = s3d.at(base, z=0)
    base = s3d.chamfer(base, 6)
    parts.append(base)
    # Warm cream inner field, 1mm trim below the border top
    field = s3d.material(s3d.box("cream_field", 2040, 1340, 13), *FIELD)
    field = s3d.at(field, z=2)
    parts.append(field)
    # Dark indigo center medallion and corner accents, 1mm proud appliqué
    med = s3d.material(s3d.extrude(
        "center_medallion",
        s3d.poly([(0, 320), (480, 0), (0, -320), (-480, 0)], chamfer=40), 12), *MED)
    med = s3d.at(med, z=4)
    parts.append(med)
    # Chunky fringe blocks along +/-X ends, embedded into the body
    for end, ex in (("neg", -1164), ("pos", 1164)):
        for i, ly in enumerate((-420, 420)):
            tab = s3d.material(s3d.box("fringe_%s_%d" % (end, i), 72, 200, 10), *FRINGE)
            tab = s3d.at(tab, x=ex, y=ly, z=2)
            parts.append(tab)
    return s3d.assembly("rug_living_large_rect", *parts)
