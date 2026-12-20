"""220x220x380 mm long-spouted copper ceremonial oil pitcher seated at z=0."""
import sand3d as s3d

COPPER = ("copper", "#C46D3B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ewer_foot", 110, 24), *COPPER), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("ewer_belly", 190), *COPPER), z=24))
        parts.append(s3d.at(s3d.material(s3d.tube("gooseneck_spout", 26, 14, 150), *COPPER), x=60, z=120, ry=35))
        parts.append(s3d.at(s3d.material(s3d.torus("scroll_handle", 110, 16), *COPPER), x=-85, z=120, rx=90))
    return s3d.assembly("wf_holi_copper_oil_pitcher", *parts)
