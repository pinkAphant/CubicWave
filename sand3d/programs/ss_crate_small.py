"""ss_crate_small: 1000 x 1000 x 1000 chalk supply cube, 45 kg dynamic prop.

Cheap-detail build, no boolean cuts: the four orange corner posts (120 x 120 x
1000, joined, flush at x/y +-500) define the envelope, and each band is one
plus-shaped prism — a full-width bar plus two edge nubs — whose open corner
columns exactly seat the posts, so no faces coincide. crate_base is the slate
plinth band (z 0..60); crate_body is the chalk band z 60..1000 (body and lid
merged: the 940 seam was invisible, same material and cross-section). The
handhold pockets, lid-seam grooves and handle are dropped. Box collider mode
comes from the queue.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "crate_body",
    "mass_kg": {"crate_body": 45.0},
    "root_extras": {
        "propRole": "supply_crate",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def _plus_band(name, w, nub, h):
    """w x w square minus the four corner nub x nub columns, as one joined solid."""
    band = s3d.box(name, w, w - 2 * nub, h)
    return s3d.join(
        band,
        s3d.at(s3d.box(f"{name}_nub_p", w - 2 * nub, nub, h), y=(w - nub) / 2),
        s3d.at(s3d.box(f"{name}_nub_m", w - 2 * nub, nub, h), y=-(w - nub) / 2),
    )


def build():
    base = s3d.material(_plus_band("crate_base", 1000, 120, 60), *SLATE)
    body = s3d.material(_plus_band("crate_body", 1000, 120, 940), *CHALK, roughness=0.9)
    body = s3d.at(body, z=60)

    posts = s3d.material(
        s3d.at(s3d.box("crate_posts", 120, 120, 1000), x=440, y=440), *ORANGE
    )
    for x, y in ((-440, 440), (-440, -440), (440, -440)):
        posts = s3d.join(
            posts,
            s3d.material(s3d.at(s3d.box("post", 120, 120, 1000), x=x, y=y), *ORANGE),
        )

    return s3d.assembly("ss_crate_small", base, body, posts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_crate_small_1m.glb")
