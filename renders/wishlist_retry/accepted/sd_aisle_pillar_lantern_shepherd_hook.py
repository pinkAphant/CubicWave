"""Wedding aisle shepherd's hook with curved iron hook, brass lantern, and bow."""
import sand3d as s3d

PAINTED = ("painted_metal", "#EAE6DE")
IRON = ("painted_metal", "#2E3238")
BRASS = ("brass", "#C99A3B")
GLOW = ("light", "#FFD078")
BOW = ("fabric", "#F4C8D4")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("weighted_disk_base", 340, 40), *PAINTED))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shepherd_pole", 32, 1220), *PAINTED), z=40))
        parts.append(s3d.at(s3d.material(s3d.torus("curved_iron_hook", 120, 20), *IRON), x=48, z=1260, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_cap", 110, 24), *BRASS), x=96, z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow_core", 64, 110), *GLOW), x=96, z=1090))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 110, 24), *BRASS), x=96, z=1066))
    parts.append(s3d.at(s3d.material(s3d.box("fabric_bow_left", 56, 20, 44), *BOW), x=-34, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("fabric_bow_right", 56, 20, 44), *BOW), x=34, z=1120))
    return s3d.assembly("sd_aisle_pillar_lantern_shepherd_hook", *parts)
