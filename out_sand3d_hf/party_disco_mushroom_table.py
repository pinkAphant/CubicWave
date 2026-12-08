import sand3d as s3d

CHROME = ("chrome", "#e2e8f0")
DARK = ("chrome", "#94a3b8")
WIDTH, DEPTH, HEIGHT = 180, 180, 220


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("mirror_tile_foot", 100, 16), *DARK), z=0)
        stem = s3d.material(s3d.loft("faceted_mushroom_stem",
            s3d.at(s3d.polygon(8, 70), z=16),
            s3d.at(s3d.polygon(8, 54), z=70),
            s3d.at(s3d.polygon(8, 82), z=112)), *CHROME)
        cap = s3d.at(s3d.material(s3d.dome("wide_mirror_tile_domed_cap", 180, 108), *CHROME), z=112)
        parts.extend((base, stem, cap))
        cap_tiles = s3d.at(s3d.material(s3d.torus("cap_lower_mirror_tile_course", 170, 8), *DARK), z=116)
        parts.append(cap_tiles)
        for i in range(8):
            import math
            a = math.radians(i * 45)
            x, y = round(86 * math.cos(a)), round(86 * math.sin(a))
            parts.append(s3d.at(s3d.material(s3d.box(f"radial_mirror_grout_{i}", 8, 8, 34), *DARK), x=x, y=y, z=116))
    return s3d.assembly("party_disco_mushroom_table", *parts)
