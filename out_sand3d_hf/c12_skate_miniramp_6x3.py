"""C12 6000x3000x1200 mm backyard timber mini half-pipe bay with skatelite surface and steel copings."""
import math
import sand3d as s3d

BIRCH = ("birch", "#D8BD94")
PINE = ("pine", "#B88B58")
STEEL = ("steel", "#9EA6AE")


def build():
    parts = []
    flat_surface = s3d.at(s3d.material(s3d.box("flat_skatelite", 1840, 2948, 24), *BIRCH), z=120)
    parts.append(flat_surface)
    for jx in (-800, 0, 800):
        parts.append(s3d.at(s3d.material(s3d.box(f"flat_joist_{jx}", 80, 2948, 120), *PINE), x=jx, z=0))

    for sign, side in [(-1, "l"), (1, "r")]:
        for i in range(14):
            t0 = (i + 0.5) / 14.0
            theta = t0 * (math.pi / 2.0)
            px = sign * round(900 + 1480 * math.sin(theta))
            pz = round(1168 - 1056 * math.cos(theta))
            ry_deg = -sign * round(math.degrees(theta))
            w_seg = 180 if (i % 2 == 0) else 172
            d_seg = 2960 if (i % 2 == 0) else 2952
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"trans_{side}_{i}", w_seg, d_seg, 28), *BIRCH),
                    x=px, z=pz, ry=ry_deg,
                )
            )

        dx = sign * 2700
        parts.append(
            s3d.at(s3d.material(s3d.box(f"deck_{side}", 600, 2960, 40), *BIRCH), x=dx, z=1160)
        )
        for ry in (-1460, -730, 0, 730, 1460):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"post_outer_{side}_{ry}", 80, 60, 1160), *PINE), x=sign * 2960, y=ry, z=0)
            )
            parts.append(
                s3d.at(s3d.material(s3d.box(f"post_inner_{side}_{ry}", 80, 60, 1160), *PINE), x=sign * 2420, y=ry, z=0)
            )
            parts.append(
                s3d.at(s3d.material(s3d.box(f"rib_tie_{side}_{ry}", 1560, 48, 72), *PINE), x=sign * 2180, y=ry, z=4)
            )

        for sy in (-1480, 1480):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"side_beam_{side}_{sy}", 1400, 40, 120), *PINE), x=sign * 1650, y=sy, z=0)
            )

        with s3d.facets(10):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"steel_coping_{side}", 60, 2970), *STEEL),
                    x=sign * 2380, y=1485, z=1166, rx=90,
                )
            )

    return s3d.assembly("c12_skate_miniramp_6x3", *parts)
