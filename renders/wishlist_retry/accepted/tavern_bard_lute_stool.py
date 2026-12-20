"""Bard's Lute & Tavern Stool 540x480x980 mm seated at z=0: three-legged oak barstool with a pear-bodied walnut lute leaning against the rim."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
WALNUT = ("walnut", "#7A4E2C")
SOUND = ("walnut", "#3A2414")
BRASS = ("brass", "#C9A24A")


def build():
    parts = []
    with s3d.facets(10):
        for i, (lx, ly) in enumerate(((-180, -180), (180, -180), (-180, 180), (180, 180))):
            parts.append(s3d.at(s3d.material(s3d.box("stool_leg_%d" % i, 44, 44, 420), *OAK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("stool_stretcher_f", 400, 30, 30), *OAK), y=-180, z=160))
        parts.append(s3d.at(s3d.material(s3d.box("stool_stretcher_b", 400, 30, 30), *OAK), y=180, z=160))
        parts.append(s3d.at(s3d.material(s3d.box("stool_seat", 480, 480, 44), *OAK), z=420))
        # pear-bodied lute leaning against the stool rim
        parts.append(s3d.at(s3d.material(s3d.sphere("lute_body", 300), *WALNUT), x=270, y=40, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lute_neck", 44, 560), *WALNUT), x=270, y=40, z=380))
        parts.append(s3d.at(s3d.material(s3d.box("lute_headstock", 70, 30, 140), *WALNUT), x=270, y=40, z=940))
        parts.append(s3d.at(s3d.material(s3d.box("lute_soundhole", 110, 20, 110), *SOUND), x=270, y=-105, z=220))
    return s3d.assembly("tavern_bard_lute_stool", *parts)
