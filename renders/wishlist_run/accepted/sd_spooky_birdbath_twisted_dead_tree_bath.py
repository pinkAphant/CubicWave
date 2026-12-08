"""Gnarled dead-tree birdbath with hollowed oak basin and violet mist (620x620x1020 mm)."""
import sand3d as s3d

BARK = ("bark", "#3D3028")
OAK = ("oak", "#544234")
MIST = ("light", "#9E4CFF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("root_base", 420, 60), *BARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crooked_trunk", 110, 720), *BARK), z=60, rx=4))
        parts.append(s3d.at(s3d.material(s3d.sphere("trunk_knot", 150), *BARK), x=45, z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("basin_stem", 90, 120), *BARK), z=780))
        parts.append(s3d.at(s3d.material(s3d.tube("oak_basin", 620, 480, 120), *OAK), z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("violet_mist", 440, 20), *MIST), z=960))
    return s3d.assembly("sd_spooky_birdbath_twisted_dead_tree_bath", *parts)
