"""dining_chair_crossback_pine: 460x480x890 farmhouse X-crossback pine dining chair.

Four tapered square pine legs with box stretchers, solid chamfered pine seat
(460x440x34, seat top z=455), high rear stiles framing a diagonal X-cross pine
brace below a curved top rail at z=890. Front at -Y, floor z=0.
"""
import sand3d as s3d

W, D, H = 460, 480, 890
PINE = ("pine", "#C69B66")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "chair_body",
    "mass_kg": {"chair_body": 6.5},
    "root_extras": {"propRole": "dining_chair", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    body = s3d.material(
        s3d.at(s3d.box("chair_body", 460, 440, 34), y=-10, z=421), *PINE)
    body = s3d.join(
        body,
        # four square legs (front pair short, rear pair tall stiles)
        s3d.material(s3d.at(s3d.box("leg_front_l", 42, 42, 421), x=-190, y=-178), *PINE),
        s3d.material(s3d.at(s3d.box("leg_front_r", 42, 42, 421), x=190, y=-178), *PINE),
        s3d.material(s3d.at(s3d.box("stile_rear_l", 42, 42, 890), x=-190, y=228), *PINE),
        s3d.material(s3d.at(s3d.box("stile_rear_r", 42, 42, 890), x=190, y=228), *PINE),

        # box stretchers (ends buried in leg volumes, no coplanar faces)
        s3d.material(s3d.at(s3d.box("stretcher_front", 380, 30, 30), y=-180, z=140), *PINE),
        s3d.material(s3d.at(s3d.box("stretcher_rear", 380, 30, 30), y=222, z=300), *PINE),
        s3d.material(s3d.at(s3d.box("stretcher_side_l", 30, 360, 30), x=-190, y=-20, z=140), *PINE),
        s3d.material(s3d.at(s3d.box("stretcher_side_r", 30, 360, 30), x=190, y=-20, z=140), *PINE),
        s3d.material(s3d.at(s3d.box("stretcher_side_rear_l", 30, 420, 30), x=-190, y=25, z=300), *PINE),
        s3d.material(s3d.at(s3d.box("stretcher_side_rear_r", 30, 420, 30), x=190, y=25, z=300), *PINE),

        # horizontal back slat between the stiles
        s3d.material(s3d.at(s3d.box("back_slats_mid", 380, 24, 40), y=216, z=640), *PINE),
    )

    # diagonal X-cross pine braces: extruded slats stood up in the XZ plane,
    # staggered in Y so the crossing slats never share a face plane
    brace_a_profile = s3d.poly([(-195, 0), (-165, 0), (35, 290), (5, 290)])
    brace_a = s3d.material(s3d.extrude("x_brace_a", brace_a_profile, 24), *PINE)
    brace_a = s3d.at(brace_a, rx=90, y=206, z=545)
    brace_b_profile = s3d.poly([(165, 0), (195, 0), (-35, 290), (-5, 290)])
    brace_b = s3d.material(s3d.extrude("x_brace_b", brace_b_profile, 24), *PINE)
    brace_b = s3d.at(brace_b, rx=90, y=218, z=545)

    # curved (arched) top rail z=820..890
    rail_profile = s3d.poly([(-190, 0), (190, 0), (190, 24), (0, 70), (-190, 24)])
    top_rail = s3d.material(s3d.extrude("top_rail", rail_profile, 34), *PINE)
    top_rail = s3d.at(top_rail, rx=90, y=222, z=820)

    return s3d.assembly("dining_chair_crossback_pine", body, brace_a, brace_b,
                        top_rail)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_chair_crossback_pine.glb")
