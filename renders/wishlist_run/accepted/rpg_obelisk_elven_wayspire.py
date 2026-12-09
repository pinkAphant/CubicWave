"""Elven Crystal Wayspire 820x820x2750 mm seated at z=0: white marble swirling three-ribbed lattice spire converging around a hovering emerald seed crystal."""
import sand3d as s3d

MARBLE = ("marble", "#ECEEE8")
EMERALD = ("light", "#58FFC8")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spire_plinth", 820, 180), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spire_collar", 560, 120), *MARBLE), z=180))
        # three swirling ribs rising and converging at the crown
        for i in range(3):
            rib = s3d.material(s3d.wire("spire_rib_%d" % i, [
                (0, 0, 240), (220, 0, 900), (120, 0, 1700), (0, 0, 2480),
            ], 90), *MARBLE)
            parts.append(s3d.at(rib, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spire_crown", 140, 120), *MARBLE), z=2440))
        parts.append(s3d.at(s3d.material(s3d.cone("spire_pinnacle", 120, 190, d2=0), *MARBLE), z=2560))
        parts.append(s3d.at(s3d.material(s3d.sphere("emerald_seed", 220), *EMERALD), z=2180))
    return s3d.assembly("rpg_obelisk_elven_wayspire", *parts)
