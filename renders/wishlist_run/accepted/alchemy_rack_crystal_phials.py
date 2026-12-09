"""Crystal Phial Stand 560x260x380 mm seated at z=0: stepped walnut two-row holder displaying six faceted diamond phials with brass caps."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301E")
GLASS = ("glass", "#E8D8FF")
BRASS = ("brass", "#D8A84E")


def _phial(name, x, y, z0):
    with s3d.facets(6):
        body = s3d.material(s3d.cone(name + "_body", 56, 110, d2=34), *GLASS)
        body = s3d.at(body, x=x, y=y, z=z0)
        gem = s3d.material(s3d.cone(name + "_gem", 34, 56, d2=0), *GLASS)
        gem = s3d.at(gem, x=x, y=y, z=z0 + 110)
        cap = s3d.material(s3d.cylinder(name + "_cap", 24, 24), *BRASS)
        cap = s3d.at(cap, x=x, y=y, z=z0 + 166)
    return [body, gem, cap]


def build():
    parts = []
    # stepped walnut two-row holder
    parts.append(s3d.material(s3d.box("holder_front", 560, 130, 48), *WALNUT))
    parts.append(s3d.at(s3d.material(s3d.box("holder_back", 560, 130, 96), *WALNUT), y=65, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("holder_rail", 560, 20, 24), *WALNUT), y=-65, z=48))
    # six faceted diamond phials: three front, three back
    for i, x in enumerate((-180, 0, 180)):
        parts += _phial("phial_f%d" % i, x, -65, 48)
        parts += _phial("phial_b%d" % i, x, 65, 96)
    return s3d.assembly("alchemy_rack_crystal_phials", *parts)
