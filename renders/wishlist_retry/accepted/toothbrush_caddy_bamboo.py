"""Partitioned matte-white and oak bamboo bathroom caddy holding two toothbrushes and toothpaste."""
import sand3d as s3d

WHITE = ("plastic", "#F0F2F5")
OAK = ("oak", "#B88A56")
MINT = ("plastic", "#42C4A6")
CORAL = ("plastic", "#E86A58")


def build():
    parts = []
    # Matte-white partitioned caddy base (145 x 92 x 42 at z=0)
    caddy_base = s3d.at(s3d.material(s3d.box("caddy_base", 145, 92, 42), *WHITE), z=0)
    parts.append(caddy_base)

    # Oak bamboo divider wall & raised back lip
    divider = s3d.at(s3d.material(s3d.box("oak_divider", 12, 84, 48), *OAK), x=18, z=42)
    back_lip = s3d.at(s3d.material(s3d.box("oak_back_lip", 137, 12, 24), *OAK), y=40, z=42)
    parts.extend([divider, back_lip])

    # Two upright toothbrushes (mint & coral)
    with s3d.facets(6):
        for idx, (bx, mat) in enumerate(((-42, MINT), (-12, CORAL))):
            handle = s3d.at(s3d.material(s3d.cylinder(f"brush_handle_{idx}", 12, 96), *mat), x=bx, y=8, z=42)
            head = s3d.at(s3d.material(s3d.box(f"brush_head_{idx}", 10, 10, 22), *mat), x=bx, y=8, z=138)
            parts.extend([handle, head])

    # Toothpaste tube lying in right compartment
    with s3d.facets(6):
        tube = s3d.at(s3d.material(s3d.cylinder("toothpaste_tube", 22, 76), *WHITE), x=56, y=-26, z=53, ry=90)
        cap = s3d.at(s3d.material(s3d.cylinder("toothpaste_cap", 16, 14), *MINT), x=56, y=42, z=53, ry=90)
        parts.extend([tube, cap])

    return s3d.assembly("toothbrush_caddy_bamboo", *parts)
