"""Pair of holiday mugs with mini gingerbread house rimmers seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#FAF7F2")
OAK = ("oak", "#9E6234")
RED = ("glossy_plastic", "#D42626")
GREEN = ("glossy_plastic", "#1F7A3D")
WHITE = ("snow", "#F4F6F8")


def build():
    parts = []
    with s3d.facets(8):
        for side, cx in [("left", -65), ("right", 65)]:
            mug = s3d.at(s3d.material(s3d.cylinder(f"holiday_mug_{side}", 82, 92), *CERAMIC), x=cx, y=0, z=0)
            handle = s3d.at(s3d.material(s3d.torus(f"mug_handle_{side}", 48, 12), *CERAMIC), x=cx + 48, y=0, z=46, ry=90)
            parts.extend([mug, handle])

            # Mini gingerbread house rimmer perched on mug rim (z=92..130)
            house = s3d.at(s3d.material(s3d.box(f"gingerbread_house_{side}", 64, 48, 24), *OAK), x=cx, y=0, z=92)
            roof = s3d.at(s3d.material(s3d.wedge(f"house_roof_{side}", 68, 52, 14), *RED), x=cx, y=0, z=116)
            parts.extend([house, roof])

    return s3d.assembly("xmas_gingerbread_mug_topper_set", *parts)
