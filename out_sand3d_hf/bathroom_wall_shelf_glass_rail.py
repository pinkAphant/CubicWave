"""bathroom_wall_shelf_glass_rail — 560x145x75 mm wall glass shelf with chrome gallery rail, wall at +Y."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DD")
GLASS = ("glass", "#D6E7EC")


def build():
    parts = []
    # twin chrome mounting brackets against the wall (+Y)
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"wall_plate_{tag}", 40, 10, 75), x=sx * 245, y=65, z=0), *CHROME))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"bracket_arm_{tag}", 34, 130, 14), x=sx * 245, y=0, z=0), *CHROME))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"glass_clamp_{tag}", 34, 16, 26), x=sx * 245, y=-67, z=12), *CHROME))
    # frosted tempered glass slab, front at -75
    shelf = s3d.at(s3d.material(
        s3d.box("glass_shelf", 560, 145, 14), *GLASS, opacity=0.6), y=-2, z=14)
    parts.append(shelf)
    # 10 mm chrome gallery rail along the front edge, crest at z=75
    with s3d.facets(10):
        rail = s3d.wire("gallery_rail", [(-245, -70, 70), (245, -70, 70)], 10)
        parts.append(s3d.material(rail, *CHROME))
        for sx, tag in ((-1, "l"), (1, "r")):
            post = s3d.wire(f"rail_post_{tag}",
                            [(sx * 245, -70, 28), (sx * 245, -70, 70)], 10)
            parts.append(s3d.material(post, *CHROME))
    return s3d.assembly("bathroom_wall_shelf_glass_rail", *parts)
