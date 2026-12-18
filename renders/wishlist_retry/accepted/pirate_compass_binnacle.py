"""Brass Ship's Compass Binnacle 540x540x1240 mm seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#E2B44C")
GLASS = ("glass", "#D8F2F8")
FLAME = ("light", "#FFB842")


def build():
    parts = []
    with s3d.facets(12):
        # Tapered walnut pedestal stand (z=0..820)
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 540, 60), *WALNUT), z=0)
        col = s3d.at(s3d.material(s3d.cone("stand_column", 280, 760, d2=180), *WALNUT), z=60)
        cap = s3d.at(s3d.material(s3d.cylinder("stand_cap", 420, 40), *WALNUT), z=820)
        parts.extend([base, col, cap])

        # Hooded brass binnacle dome (z=860..1240)
        binn = s3d.at(s3d.material(s3d.cylinder("binnacle_drum", 340, 260), *BRASS), z=860)
        hood = s3d.at(s3d.material(s3d.dome("binnacle_hood", 360, 120), *BRASS), z=1120)
        parts.extend([binn, hood])

        # Front glass compass window + glowing oil lamp flame
        win = s3d.at(s3d.material(s3d.box("compass_window", 140, 24, 140), *GLASS), y=-170, z=920)
        flame = s3d.at(s3d.material(s3d.sphere("oil_lamp_flame", 48), *FLAME), y=-140, z=960)
        parts.extend([win, flame])

    return s3d.assembly("pirate_compass_binnacle", *parts)
