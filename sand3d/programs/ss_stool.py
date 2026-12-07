"""ss_stool: 350 x 350 x 600 faceted stool, 6 kg dynamic prop.

stool_seat (chalk octagon polygon(8, 350) x 40, z 560..600) carries the mass
and defines the 350 x 350 envelope with its across-corners vertices;
stool_legs (slate, four 30 x 30 x 560 joined at (x,y) = (+-124, 0) and
(0, +-124)) sit under the four cardinal octagon vertices, fully inside the
seat plan. Vertical legs, no cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "stool_seat",
    "mass_kg": {"stool_seat": 6.0},
    "root_extras": {
        "propRole": "stool",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    seat = s3d.material(
        s3d.at(s3d.extrude("stool_seat", s3d.polygon(8, 350), 40), z=560),
        *CHALK, roughness=0.9,
    )
    legs = s3d.material(
        s3d.at(s3d.box("stool_legs", 30, 30, 560), x=124, z=0), *SLATE
    )
    for name, (x, y) in zip(("stool_leg_b", "stool_leg_c", "stool_leg_d"),
                            ((-124, 0), (0, 124), (0, -124))):
        legs = s3d.join(legs, s3d.material(
            s3d.at(s3d.box(name, 30, 30, 560), x=x, y=y, z=0), *SLATE))

    return s3d.assembly("ss_stool", seat, legs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_stool_0.35x0.35x0.6.glb")
