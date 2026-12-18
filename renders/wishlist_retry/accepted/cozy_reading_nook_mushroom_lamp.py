"""1970s Space-Age Murano-style glowing white glass mushroom table lamp."""
import sand3d as s3d

GLASS = ("glass", "#f6f4ec")
GLOW = ("light", "#ffe8a0")
BRASS = ("brass", "#d4af37")

WIDTH = 260
DEPTH = 260
HEIGHT = 360


def build():
    with s3d.facets(8):
        # Flared glass base (z=0..24)
        base = s3d.at(
            s3d.material(s3d.cone("mushroom_flared_base", 120, 24, d2=96), *GLASS),
            z=0,
        )
        # Flared stem (z=24..220)
        stem = s3d.at(
            s3d.material(s3d.cone("mushroom_flared_stem", 56, 196, d2=92), *GLASS),
            z=24,
        )
        # Glowing inner bulb core (z=180..240)
        bulb = s3d.at(
            s3d.material(s3d.cylinder("mushroom_glow_core", 110, 60), *GLOW),
            z=180,
        )
        # Seamless dome shade (z=220..352, d=260)
        dome = s3d.at(
            s3d.material(s3d.dome("mushroom_dome_shade", WIDTH, 132), *GLASS),
            z=220,
        )
        # Brass finial at top (z=352..360)
        finial = s3d.at(
            s3d.material(s3d.cylinder("mushroom_brass_finial", 24, 8), *BRASS),
            z=352,
        )

    return s3d.assembly(
        "cozy_reading_nook_mushroom_lamp",
        base,
        stem,
        bulb,
        dome,
        finial,
    )
