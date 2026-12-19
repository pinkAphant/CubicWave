import sand3d as s3d

FELT = ("velvet", "#1E2226")
BRASS = ("brass", "#D4A843")
ORANGE = ("plastic", "#EA580C")
WHEAT = ("oak", "#D6A74B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wide_hat_brim", 240, 10), *FELT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tapered_hat_crown", 132, 108, d2=92), *FELT), z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_band", 138, 24), *BRASS), z=20))
        parts.append(s3d.at(s3d.material(s3d.box("hat_buckle", 42, 12, 38), *BRASS), y=-69, z=14))
        for x, y, z in ((-48, 0, 118), (0, 22, 143), (48, 0, 118)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"sunflower_head_{x}", 34), *ORANGE), x=x, y=y, z=z))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flower_stem_{x}", 10, 35), *WHEAT), x=x, y=y, z=z - 30))
    return s3d.assembly("thx_pilgrim_hat_centerpiece", *parts)
