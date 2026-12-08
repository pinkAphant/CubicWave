"""Living Vine Druid Gazebo 1760x1760x2380 mm seated at z=0: four bark tree-pillar posts arching into a leaf domed canopy over a central rock meditation seat."""
import sand3d as s3d

BARK = ("bark", "#5E4028")
LEAF = ("leaf", "#3A863E")
ROCK = ("rock", "#787C78")


def build():
    parts = []
    with s3d.facets(8):
        for i, (sx, sy) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tree_pillar_%d" % i, 150, 1900), *BARK), x=sx * 700, y=sy * 700, z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("leaf_canopy", 1760, 480), *LEAF), z=1900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("meditation_seat", 520, 420), *ROCK), z=0))
    return s3d.assembly("druid_hanging_vine_gazebo", *parts)
