"""Heavy faceted glass kerosene table lighter seated at z=0 with chrome dome top and removable striker wand."""
import sand3d as s3d

GLASS = ("glass", "#d4eef4")
CHROME = ("chrome", "#c0c8d0")
STEEL = ("brushed_steel", "#b8c0c8")


def build():
    parts = []
    with s3d.facets(8):
        # Heavy faceted glass reservoir (72 x 72 x 68 at z=0)
        reservoir = s3d.at(
            s3d.material(s3d.cylinder("glass_reservoir", 72, 68), *GLASS),
            z=0,
        )
        parts.append(reservoir)

        # Chrome dome top (z=68..88)
        dome = s3d.at(
            s3d.material(s3d.dome("chrome_dome_top", 56, 20), *CHROME),
            z=68,
        )
        parts.append(dome)

        # Removable steel striker wand seated on chrome dome (z=88..108)
        wand = s3d.at(
            s3d.material(s3d.cylinder("striker_wand", 10, 20), *STEEL),
            z=88,
        )
        parts.append(wand)

    return s3d.assembly("lighter_kerosene_table", *parts)
