"""Elven Crystal Wayspire 820x820x2750 mm: white marble three-ribbed lattice spire
converging around a hovering emerald seed crystal."""
import math
import sand3d as s3d

MARBLE = ("marble", "#ECEEE8")
EMERALD = ("light", "#58FFC8")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.at(s3d.cylinder("plinth_lower", 820, 220), z=0), *MARBLE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("plinth_upper", 600, 160), z=220), *MARBLE))
        # three swirling lattice ribs rising to z=2500
        for i in range(3):
            a = math.radians(i * 120)
            rib = s3d.wire(f"lattice_rib_{i}", [
                (round(220 * math.cos(a)), round(220 * math.sin(a)), 380),
                (round(300 * math.cos(a)), round(300 * math.sin(a)), 1100),
                (round(200 * math.cos(a + 0.9)), round(200 * math.sin(a + 0.9)), 1800),
                (0, 0, 2500),
            ], 70)
            parts.append(s3d.material(rib, *MARBLE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("spire_crown", 120, 120), z=2480), *MARBLE))
        parts.append(s3d.material(s3d.at(s3d.sphere("emerald_seed", 240), z=2510), *EMERALD))
    return s3d.assembly("rpg_obelisk_elven_wayspire", *parts)
