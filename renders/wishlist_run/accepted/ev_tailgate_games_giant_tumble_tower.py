"""Stylized low-poly 18-level giant Jenga-style timber tower on oak crate."""
import sand3d as s3d

PINE = ("pine", "#cfa064")
OAK = ("oak", "#7e522e")


def build():
    parts = []
    with s3d.facets(12):
        # Oak crate pedestal (480 x 480 x 220 at z=0)
        pedestal = s3d.at(
            s3d.material(s3d.box("oak_crate_pedestal", 480, 480, 220), *OAK),
            z=0,
        )
        parts.append(pedestal)

        # 18 alternating pine timber blocks (54 mm tall each, 120 x 480 / 480 x 120)
        for i in range(18):
            bz = 220 + i * 54
            if i % 2 == 0:
                block = s3d.at(
                    s3d.material(s3d.box(f"pine_block_x_{i}", 120, 480, 54), *PINE),
                    x=0,
                    y=0,
                    z=bz,
                )
            else:
                block = s3d.at(
                    s3d.material(s3d.box(f"pine_block_y_{i}", 480, 120, 54), *PINE),
                    x=0,
                    y=0,
                    z=bz,
                )
            parts.append(block)

    return s3d.assembly("ev_tailgate_games_giant_tumble_tower", *parts)
