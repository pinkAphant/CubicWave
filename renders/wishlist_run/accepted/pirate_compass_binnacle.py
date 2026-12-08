"""Brass Ship's Compass Binnacle 540x540x1240 mm seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#E2B44C")
GLASS = ("glass", "#D8F2F8")
FLAME = ("light", "#FFAA33")


def build():
    parts = []
    with s3d.facets(12):
        # Tapered walnut pedestal stand (z=0..920)
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 540, 60), *WALNUT), z=0)
        col = s3d.at(s3d.material(s3d.cone("stand_column", 260, 860, d2=180), *WALNUT), z=60)
        cap = s3d.at(s3d.material(s3d.cylinder("stand_cap", 340, 40), *WALNUT), z=920)
        parts.extend([base, col, cap])

        # Hooded brass binnacle dome (z=960..1240)
        binn = s3d.at(s3d.material(s3d.cylinder("binnacle_drum", 320, 200), *BRASS), z=960)
        hood = s3d.at(s3d.material(s3d.dome("binnacle_hood", 320, 80), *BRASS), z=1160)
        parts.extend([binn, hood])

        # Front glass window + glowing oil lamp inside
        win = s3d.at(s3d.material(s3d.box("compass_window", 140, 20, 120), *GLASS), y=-156, z=1000)
        lamp = s3d.at(s3d.material(s3d.sphere("oil_lamp_glow", 60), *FLAME), y=-40, z=1030)
        parts.extend([win, lamp])

    return s3d.assembly("pirate_compass_binnacle", *parts)
