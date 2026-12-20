"""Three-tier illuminated chrome party punch fountain with scalloped bowls."""
import sand3d as s3d

CHROME = ("chrome", "#DCE2E8")
PINK_LIGHT = ("light", "#EC4899")
GLASS = ("glass", "#F472B6")

WIDTH = 340
DEPTH = 340
HEIGHT = 520


def build():
    parts = []
    with s3d.facets(8):
        # Fluted chrome basin at z=0..120 (d=340)
        basin_outer = s3d.at(
            s3d.material(s3d.cylinder("fountain_basin", 340, 120), *CHROME),
            z=0,
        )
        basin_cav = s3d.at(
            s3d.cylinder("fountain_basin_cav", 280, 90),
            z=36,
        )
        basin = s3d.cut(basin_outer, basin_cav)
        parts.append(basin)

        # Illuminated pink base ring at z=120..140 (d=340)
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("fountain_light_ring", 340, 20), *PINK_LIGHT),
            z=120,
        )
        parts.append(base_ring)

        # Central chrome column at z=140..520 (d=48)
        column = s3d.at(
            s3d.material(s3d.cylinder("fountain_column", 48, 380), *CHROME),
            z=140,
        )
        parts.append(column)

        # 3 cascading glass scalloped bowls (d=260, 190, 120)
        for idx, (bz, bd, bh) in enumerate([(160, 260, 64), (270, 190, 56), (380, 120, 48)]):
            bowl_outer = s3d.at(
                s3d.material(s3d.cylinder(f"fountain_bowl_{idx}", bd, bh), *GLASS),
                z=bz,
            )
            bowl_cav = s3d.at(
                s3d.cylinder(f"fountain_bowl_cav_{idx}", bd - 24, bh - 16),
                z=bz + 16,
            )
            parts.append(s3d.cut(bowl_outer, bowl_cav))

    return s3d.assembly("party_punch_fountain_chrome", *parts)
