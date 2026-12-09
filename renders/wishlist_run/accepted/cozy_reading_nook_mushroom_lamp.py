"""1970s Space-Age Murano-style glowing white glass mushroom table lamp."""
import sand3d as s3d

GLASS = ("glass", "#f6f4ec")
GLOW = ("light", "#ffe8a0")
BRASS = ("brass", "#d8a84e")


def build():
    parts = []
    with s3d.facets(12):
        # Flared glass base seated at z=0
        base = s3d.at(
            s3d.material(s3d.cone("mushroom_flared_base", 140, 48, d2=96), *GLASS),
            z=0,
        )
        # Flared stem
        stem = s3d.at(
            s3d.material(s3d.cone("mushroom_flared_stem", 96, 132, d2=110), *GLASS),
            z=48,
        )
        # Glowing inner light core
        core = s3d.at(
            s3d.material(s3d.cylinder("mushroom_glow_core", 110, 120), *GLOW),
            z=120,
        )
        # Seamless dome shade (hollowed underneath via shell)
        shade_outer = s3d.at(
            s3d.material(s3d.dome("mushroom_dome_shade", 260, 180), *GLASS),
            z=180,
        )
        shade_cut = s3d.at(
            s3d.cylinder("mushroom_shade_cavity", 220, 140),
            z=160,
        )
        shade = s3d.cut(shade_outer, shade_cut)
        parts.extend([base, stem, core, shade])

    return s3d.assembly("cozy_reading_nook_mushroom_lamp", *parts)
