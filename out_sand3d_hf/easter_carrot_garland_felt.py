import sand3d as s3d

WIDTH = 1200
DEPTH = 45
HEIGHT = 180
JUTE = ("oak", "#b5895a")
CARROT = ("velvet", "#f97316")
LEAF = ("velvet", "#22c55e")
SNOW = ("snow", "#faf7f2")


def build():
    parts = [s3d.at(s3d.material(s3d.box("jute_mantel_cord", 1200, 10, 10), *JUTE), z=140)]
    with s3d.facets(8):
        for i, x in enumerate((-500, -300, -100, 100, 300, 500)):
            carrot = s3d.cone(f"plush_carrot_{i + 1}", 8, 130, d2=45)
            parts.append(s3d.at(s3d.material(carrot, *CARROT), x=x, z=0))
            leaf = s3d.wedge(f"felt_leafy_top_{i + 1}", 24, 10, 50, top=4)
            parts.append(s3d.at(s3d.material(leaf, *LEAF), x=x, z=130))
        for i, x in enumerate((-400, 0, 400)):
            pom = s3d.cone(f"bunny_tail_pom_{i + 1}", 45, 45, d2=25)
            parts.append(s3d.at(s3d.material(pom, *SNOW), x=x, z=100))
    return s3d.assembly("easter_carrot_garland_felt", *parts)
