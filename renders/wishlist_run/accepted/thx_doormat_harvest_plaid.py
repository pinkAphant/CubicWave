"""Layered buffalo-plaid and coir autumn welcome mat."""
import sand3d as s3d

PLAID_ORANGE = ("velvet", "#ea580c")
PLAID_DARK = ("velvet", "#1e2226")
COPPER = ("copper", "#c47a4a")
COIR = ("oak", "#b5895a")
BRASS = ("brass", "#d8a84e")


def build():
    parts = []
    # Lower buffalo-plaid rug: 760 x 460 x 12 at z=0
    parts.append(s3d.at(s3d.material(s3d.box("plaid_base_orange", 760, 460, 12), *PLAID_ORANGE), z=0))
    for i, bx in enumerate((-280, -140, 0, 140, 280)):
        parts.append(s3d.at(s3d.material(s3d.box(f"plaid_warp_{i}", 48, 460, 10), *PLAID_DARK), x=bx, z=12))
    for i, by in enumerate((-150, 0, 150)):
        parts.append(s3d.at(s3d.material(s3d.box(f"plaid_weft_{i}", 760, 48, 10), *PLAID_DARK), y=by, z=12))

    # Upper coir welcome mat: 620 x 360 x 10 at z=12
    parts.append(s3d.at(s3d.material(s3d.box("coir_mat", 620, 360, 10), *COIR), z=12))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gather_badge", 140, 10), *BRASS), z=12))

    return s3d.assembly("thx_doormat_harvest_plaid", *parts)
