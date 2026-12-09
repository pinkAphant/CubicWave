"""Carved oak forest totem wrapped in leaf vines, crowned with branching bark antlers."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
LEAF = ("leaf", "#3C883E")
BARK = ("bark", "#7A5C3C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_base", 520, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_trunk", 280, 1480), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_crown", 360, 140), *OAK), z=1600))
        # Carved face relief
        parts.append(s3d.at(s3d.material(s3d.box("totem_face", 220, 60, 260), *OAK), y=-140, z=1280))
        # Leaf vines spiraling the trunk
        for i in range(6):
            ang = i * 60
            parts.append(s3d.at(s3d.material(s3d.box(f"vine_leaf_{i}", 120, 40, 60), *LEAF),
                                x=0, y=-150, z=300 + i * 220, rz=ang))
        # Branching stag antlers
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"antler_main_{sx}", 60, 60, 420), *BARK),
                                x=sx * 120, z=1700, ry=sx * 25))
            parts.append(s3d.at(s3d.material(s3d.box(f"antler_tine_{sx}", 50, 50, 200), *BARK),
                                x=sx * 260, z=1900, ry=sx * 40))
    return s3d.assembly("druid_antler_totem_pole", *parts)
