"""Three-tier illuminated chrome party punch fountain with scalloped bowls."""
import sand3d as s3d

CHROME = ("chrome", "#DCE2E8")
PINK_LIGHT = ("light", "#EC4899")
GLASS = ("glass", "#F472B6")
CUP = ("ceramic", "#FDF2F8")


def build():
    parts = []
    with s3d.facets(8):
        # Fluted chrome basin at z=0 (340 x 340 x 120)
        basin_outer = s3d.at(
            s3d.material(s3d.cylinder("fountain_basin", 340, 120), *CHROME),
            z=0,
        )
        basin_cav = s3d.at(
            s3d.cylinder("fountain_basin_cav", 280, 90),
            z=40,
        )
        basin = s3d.cut(basin_outer, basin_cav)
        parts.append(basin)

        # Illuminated pink base ring at z=120..140
        base_ring = s3d.at(
            s3d.material(s3d.torus("fountain_light_ring", 240, 20), *PINK_LIGHT),
            z=120,
        )
        parts.append(base_ring)

        # Central chrome column at z=140..520
        column = s3d.at(
            s3d.material(s3d.cylinder("fountain_column", 48, 380), *CHROME),
            z=140,
        )
        parts.append(column)

        # 3 cascading glass scalloped bowls with cups
        for idx, (bz, bd, bh) in enumerate([(180, 220, 70), (290, 160, 60), (390, 110, 50)]):
            bowl_outer = s3d.at(
                s3d.material(s3d.cone(f"punch_bowl_{idx}", bd, bh, d2=int(bd * 0.55)), *GLASS),
                z=bz,
            )
            parts.append(bowl_outer)

            for c_idx in range(3):
                import math
                ang = c_idx * 2.094 + idx * 0.5
                cx = int(math.cos(ang) * (bd * 0.32))
                cy = int(math.sin(ang) * (bd * 0.32))
                cup = s3d.at(
                    s3d.material(s3d.cylinder(f"punch_cup_{idx}_{c_idx}", 34, 44), *CUP),
                    x=cx,
                    y=cy,
                    z=bz + bh - 10,
                )
                parts.append(cup)

    return s3d.assembly("party_punch_fountain_chrome", *parts)
