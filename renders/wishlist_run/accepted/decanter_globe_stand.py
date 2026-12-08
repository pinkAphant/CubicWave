"""Curved oak cradle stand holding a tilted world-globe liquor decanter."""
import sand3d as s3d

OAK = ("oak", "#8C623C")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    with s3d.facets(8):
        # Curved oak cradle stand seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 168, 24), *OAK), z=0)
        cradle = s3d.at(s3d.material(s3d.torus("oak_cradle", 156, 16), *OAK), z=118)
        parts.extend([base, cradle])
        for sx in (-1, 1):
            strut = s3d.at(s3d.material(s3d.box(f"cradle_strut_{sx}", 16, 16, 100), *OAK), x=sx * 72, z=24)
            parts.append(strut)

        # Tilted glass world-globe decanter
        with s3d.facets(8):
            globe = s3d.at(s3d.material(s3d.sphere("globe_decanter", 148), *GLASS), z=96, ry=18)
            neck = s3d.at(s3d.material(s3d.cylinder("globe_neck", 36, 48), *GLASS), x=24, z=210, ry=18)
            spout = s3d.at(s3d.material(s3d.cone("brass_spout", 28, 36, d2=12), *BRASS), x=42, z=248, ry=18)
            parts.extend([globe, neck, spout])

    return s3d.assembly("decanter_globe_stand", *parts)
