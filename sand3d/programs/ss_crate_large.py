"""ss_crate_large: 1500 x 1500 x 1500 chalk cargo cube, 120 kg dynamic prop.

Cheap-detail build, no boolean cuts: stacked full-width bands — slate base
(z 0..150), chalk body (z 150..1350) and teal top band (z 1350..1500) — each a
plus-shaped prism whose open corner columns seat the four slate crate_posts
(150 x 150 x 1500, joined, flush at x/y +-750), so no faces coincide. The old
rib grooves and recessed stripe pockets are dropped. Box collider mode comes
from the queue.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "crate_body",
    "mass_kg": {"crate_body": 120.0},
    "root_extras": {
        "propRole": "cargo_pod",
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
    base = s3d.material(_plus_band("crate_base", 1500, 150, 150), *SLATE)
    body = s3d.material(_plus_band("crate_body", 1500, 150, 1200), *CHALK, roughness=0.9)
    body = s3d.at(body, z=150)
    band = s3d.material(_plus_band("crate_band", 1500, 150, 150), *TEAL)
    band = s3d.at(band, z=1350)

    posts = s3d.material(
        s3d.at(s3d.box("crate_posts", 150, 150, 1500), x=675, y=675), *SLATE
    )
    for x, y in ((-675, 675), (-675, -675), (675, -675)):
        posts = s3d.join(
            posts,
            s3d.material(s3d.at(s3d.box("post", 150, 150, 1500), x=x, y=y), *SLATE),
        )

    return s3d.assembly("ss_crate_large", base, body, band, posts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_crate_large_1.5m.glb")
