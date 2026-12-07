"""ss_chair: 450 x 450 x 900 station chair, 8 kg dynamic prop.

chair_seat (chalk, 450 x 450 x 40, z 420..460) carries the mass;
chair_legs (slate, four 40 x 40 x 420 joined at x=+-185, y=+-185); chair_posts
(slate, two 40 x 40 x 440 joined at x=+-185, y=175, z 460..900) rise from the
seat rear; chair_back (teal, 450 x 30 x 440, y in [195, 225], z 460..900)
abuts the post fronts as a full-width backrest pad. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "chair_seat",
    "mass_kg": {"chair_seat": 8.0},
    "root_extras": {
        "propRole": "chair",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    legs = s3d.material(
        s3d.at(s3d.box("chair_legs", 40, 40, 420), x=185, y=185, z=0), *SLATE
    )
    for name, (x, y) in zip(("chair_leg_b", "chair_leg_c", "chair_leg_d"),
                            ((185, -185), (-185, 185), (-185, -185))):
        legs = s3d.join(legs, s3d.material(
            s3d.at(s3d.box(name, 40, 40, 420), x=x, y=y, z=0), *SLATE))

    seat = s3d.material(
        s3d.at(s3d.box("chair_seat", 450, 450, 40), z=420), *CHALK, roughness=0.9
    )

    posts = s3d.material(
        s3d.at(s3d.box("chair_posts", 40, 40, 440), x=185, y=175, z=460), *SLATE
    )
    posts = s3d.join(posts, s3d.material(
        s3d.at(s3d.box("chair_post_b", 40, 40, 440), x=-185, y=175, z=460), *SLATE))

    back = s3d.material(
        s3d.at(s3d.box("chair_back", 450, 30, 440), y=210, z=460), *TEAL
    )

    return s3d.assembly("ss_chair", seat, legs, posts, back)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_chair_0.45x0.45x0.9.glb")
