"""Glazed ceramic dish of caramelized pecan pie seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#faf7f2")
OAK = ("oak", "#7a421d")
PECAN = ("oak", "#5c3a21")


def build():
    with s3d.facets(8):
        dish = s3d.at(
            s3d.material(s3d.cone("scalloped_ceramic_dish", 260, 34, d2=220), *CERAMIC),
            z=0,
        )
        filling = s3d.at(
            s3d.material(s3d.cylinder("caramelized_pie_filling", 216, 24), *OAK),
            z=34,
        )
        parts = [dish, filling]
        for i in range(8):
            import math
            angle = i * 2 * math.pi / 8
            px = int(round(72 * math.cos(angle)))
            py = int(round(72 * math.sin(angle)))
            pecan = s3d.at(
                s3d.material(s3d.cylinder(f"pecan_half_{i}", 34, 12), *PECAN),
                x=px,
                y=py,
                z=58 - 12,
            )
            parts.append(pecan)
        center_pecan = s3d.at(
            s3d.material(s3d.cylinder("center_pecan_half", 36, 12), *PECAN),
            z=58 - 12,
        )
        parts.append(center_pecan)

    return s3d.assembly("thx_pecan_pie_ceramic_dish", *parts)
