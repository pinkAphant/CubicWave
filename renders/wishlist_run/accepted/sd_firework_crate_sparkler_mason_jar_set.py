"""Patriotic sparkler jar caddy with two mason jars, wire sparklers, and star ribbons."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
GLASS = ("glass", "#DCEEF4")
STEEL = ("steel", "#8E969E")
BLUE = ("fabric", "#2452B8")

W, D, H = 320, 220, 360


def build():
    parts = []
    # Open oak crate (320 x 220 x 140)
    crate_floor = s3d.at(s3d.material(s3d.box("crate_floor", 320, 220, 16), *OAK), z=0)
    crate_front = s3d.at(s3d.material(s3d.box("crate_front", 320, 16, 124), *OAK), y=-102, z=16)
    crate_back = s3d.at(s3d.material(s3d.box("crate_back", 320, 16, 124), *OAK), y=102, z=16)
    crate_left = s3d.at(s3d.material(s3d.box("crate_left", 16, 188, 124), *OAK), x=-152, z=16)
    crate_right = s3d.at(s3d.material(s3d.box("crate_right", 16, 188, 124), *OAK), x=152, z=16)
    parts.extend([crate_floor, crate_front, crate_back, crate_left, crate_right])

    # Two glass mason jars packed with steel wire sparklers and blue star ribbons
    with s3d.facets(10):
        for jx in (-76, 76):
            jar = s3d.at(s3d.material(s3d.cylinder(f"mason_jar_{jx}", 110, 160), *GLASS), x=jx, z=16)
            parts.append(jar)
            # Steel wire sparklers protruding from jar mouths
            for sx, sy in ((-18, -12), (14, 16), (0, -20)):
                sparkler = s3d.at(
                    s3d.material(s3d.cylinder(f"sparkler_{jx}_{sx}_{sy}", 10, 184), *STEEL),
                    x=jx + sx,
                    y=sy,
                    z=176,
                )
                parts.append(sparkler)
            # Fabric star ribbon tied around jar neck
            ribbon = s3d.at(s3d.material(s3d.box(f"star_ribbon_{jx}", 116, 116, 16), *BLUE), x=jx, z=140)
            parts.append(ribbon)

    return s3d.assembly("sd_firework_crate_sparkler_mason_jar_set", *parts)
