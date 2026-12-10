"""Vice City C12 miami_mint glass block door seated at z=0: seafoam mint (#7ed9c4) and coral (#f26d5b) real double glass lobby door flanked by curved glass-block sidelights. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MINT = ("painted_metal", "#7ED9C4")
CORAL = ("painted_metal", "#F26D5B")
GLASS = ("glass", "#B8F0E6")
BRASS = ("brass", "#D8A84E")
CONCRETE = ("concrete", "#D8D2C4")

W, D, H = 1500, 150, 2150


def build():
    parts = []
    # concrete threshold + twin coral door jambs + mint lintel
    parts.append(s3d.material(s3d.box("threshold", W, D, 40), *CONCRETE))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"jamb_{sx}", 90, D, H - 40), *CORAL),
                            x=sx * (W / 2 - 45), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", W - 180, D, 120), *MINT), z=H - 120))

    # twin coral-framed glass leaves with brass kick plates and handles
    for sx in (-1, 1):
        cx = sx * 330
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_glass_{sx}", 560, 30, 1830), *GLASS),
                            x=cx, z=60))
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_kick_{sx}", 560, 40, 220), *BRASS),
                            x=cx, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_stile_{sx}", 60, 50, 1870), *CORAL),
                            x=sx * 600, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{sx}", 30, 60, 300), *BRASS),
                            x=sx * 90, y=-45, z=950))

    # curved glass-block sidelights flanking the leaves
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sidelight_{sx}", 120, 1830), *GLASS),
                                x=sx * 645, z=40))
    return s3d.assembly("vice_mint_glass_block_door", *parts)
