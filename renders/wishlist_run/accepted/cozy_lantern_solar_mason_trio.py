"""Trio of fairy-light solar mason jar lanterns on a cedar plank."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
GLASS = ("glass", "#E6F4FA")
GLOW = ("light", "#FFE169")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Cedar plank tray (320 x 120 x 24 at z=0)
    tray = s3d.at(s3d.material(s3d.box("cedar_plank_tray", 320, 120, 24), *OAK), z=0)
    parts.append(tray)

    with s3d.facets(8):
        for idx, jx in enumerate((-100, 0, 100)):
            jar = s3d.at(s3d.material(s3d.cylinder(f"mason_jar_{idx}", 84, 110), *GLASS), x=jx, z=24)
            glow = s3d.at(s3d.material(s3d.cylinder(f"firefly_glow_{idx}", 64, 76), *GLOW), x=jx, z=24)
            lid = s3d.at(s3d.material(s3d.cylinder(f"brass_lid_{idx}", 88, 14), *BRASS), x=jx, z=134)
            parts.extend([jar, glow, lid])

    return s3d.assembly("cozy_lantern_solar_mason_trio", *parts)
