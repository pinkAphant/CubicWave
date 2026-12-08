"""Partitioned matte-white and oak bamboo bathroom caddy holding two toothbrushes and toothpaste."""
import sand3d as s3d

WHITE = ("plastic", "#F0F2F5")
OAK = ("oak", "#B88A56")
MINT = ("plastic", "#48C4C8")
CORAL = ("plastic", "#F26D5B")
BRISTLE = ("plastic", "#FFFFFF")


def build():
    parts = []
    # Matte-white partitioned caddy base (145 x 92 x 42 at z=0)
    caddy_base = s3d.at(s3d.material(s3d.box("caddy_base", 145, 92, 42), *WHITE), z=0)
    caddy_cav = s3d.at(s3d.box("caddy_cav", 125, 72, 34), z=10)
    parts.append(s3d.cut(caddy_base, caddy_cav))

    # Oak bamboo divider wall inside caddy
    parts.append(s3d.at(s3d.material(s3d.box("bamboo_divider", 10, 72, 34), *OAK), x=18, z=10))

    # Two upright toothbrushes (max z=118)
    with s3d.facets(6):
        for idx, (bx, hx_mat) in enumerate(((-32, MINT), (-8, CORAL))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"brush_handle_{idx}", 10, 96), *hx_mat), x=bx, y=0, z=10))
            parts.append(s3d.at(s3d.material(s3d.box(f"brush_head_{idx}", 10, 10, 12), *BRISTLE), x=bx, y=0, z=106))

        # Toothpaste tube lying in right compartment
        parts.append(s3d.at(s3d.material(s3d.cylinder("toothpaste_tube", 22, 72), *WHITE), x=52, y=-36, z=21, rx=-90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("toothpaste_cap", 14, 12), *MINT), x=52, y=36, z=21, rx=-90))

    return s3d.assembly("toothbrush_caddy_bamboo", *parts)
