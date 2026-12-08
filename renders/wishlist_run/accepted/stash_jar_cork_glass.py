"""Wide-mouth glass apothecary stash jar with chunky tapered cork stopper."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
BARK = ("bark", "#a87e52")


def build():
    with s3d.facets(12):
        jar_profile = s3d.poly([
            (0, 0),
            (36, 0),
            (46, 22),
            (46, 76),
            (34, 96),
            (34, 108),
            (26, 108),
            (26, 94),
            (36, 72),
            (36, 22),
            (0, 12),
        ])
        jar = s3d.at(s3d.material(s3d.revolve("apothecary_jar", jar_profile), *GLASS), z=0)

        cork_profile = s3d.poly([
            (0, 0),
            (24, 0),
            (28, 20),
            (22, 20),
            (0, 20),
        ])
        cork = s3d.at(s3d.material(s3d.revolve("tapered_cork", cork_profile), *BARK), z=108)

    return s3d.assembly("stash_jar_cork_glass", jar, cork)
