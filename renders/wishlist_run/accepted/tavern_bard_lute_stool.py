"""Bard's Lute & Tavern Stool 540x480x980 mm seated at z=0: three-legged oak barstool with a pear-bodied walnut stringed lute leaning against the rim (s3d.facets(10))."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
WALNUT = ("walnut", "#7A4E2C")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-150, -150), (150, -150), (0, 170))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("stool_leg_%d" % i, 44, 440), *OAK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_seat", 420, 44), *OAK), z=440))
        # pear-bodied lute leaning against the seat rim
        parts.append(s3d.at(s3d.material(s3d.sphere("lute_body", 300), *WALNUT), x=220, y=-40, z=120, ry=-12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lute_neck", 44, 560), *WALNUT), x=250, y=-40, z=380, ry=-12))
        parts.append(s3d.at(s3d.material(s3d.box("lute_headstock", 70, 30, 160), *WALNUT), x=350, y=-40, z=900, ry=-12))
        parts.append(s3d.at(s3d.material(s3d.box("lute_strings", 12, 12, 520), *BRASS), x=235, y=-120, z=300, ry=-12))
    return s3d.assembly("tavern_bard_lute_stool", *parts)
