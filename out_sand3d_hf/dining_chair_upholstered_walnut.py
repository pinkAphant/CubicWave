"""dining_chair_upholstered_walnut: 480x520x860 mid-century walnut dining chair.

Tapered walnut frame (#5B3B22) with rear stiles; chamfered padded oatmeal
fabric seat cushion (seat top z=460, fabric #DDD5C7) and a curved padded back
panel (440x65x230 at z=610..840). Front at -Y, floor z=0.
"""
import sand3d as s3d

W, D, H = 480, 520, 860
WALNUT = ("walnut", "#5B3B22")
FABRIC = ("fabric", "#DDD5C7")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "chair_body",
    "mass_kg": {"chair_body": 7.0},
    "root_extras": {"propRole": "dining_chair", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # tapered-look chamfered front legs
    leg_fl = s3d.at(s3d.box("leg_front_l", 38, 38, 390), x=-190, y=-250, z=0)
    leg_fl = s3d.material(s3d.chamfer(leg_fl, 4, "bottom"), *WALNUT)
    leg_fr = s3d.at(s3d.box("leg_front_r", 38, 38, 390), x=190, y=-250, z=0)
    leg_fr = s3d.material(s3d.chamfer(leg_fr, 4, "bottom"), *WALNUT)

    # joined walnut frame: seat slab, rear stiles, rails and rungs
    body = s3d.material(
        s3d.at(s3d.box("chair_body", 480, 460, 20), y=-20, z=375), *WALNUT)
    body = s3d.join(
        body,
        s3d.material(s3d.at(s3d.box("stile_rear_l", 34, 34, 860), x=-190, y=205), *WALNUT),
        s3d.material(s3d.at(s3d.box("stile_rear_r", 34, 34, 860), x=190, y=205), *WALNUT),
        # side seat rails reaching from front legs to rear stiles
        s3d.material(s3d.at(s3d.box("seat_rail_l", 30, 470, 60), x=-200, y=-14, z=365), *WALNUT),
        s3d.material(s3d.at(s3d.box("seat_rail_r", 30, 470, 60), x=200, y=-14, z=365), *WALNUT),
        s3d.material(s3d.at(s3d.box("seat_rail_rear", 400, 30, 60), y=205, z=365), *WALNUT),
        # lower rungs
        s3d.material(s3d.at(s3d.box("rung_front", 380, 24, 24), y=-250, z=130), *WALNUT),
        s3d.material(s3d.at(s3d.box("rung_side_l", 24, 470, 24), x=-190, y=-14, z=130), *WALNUT),
        s3d.material(s3d.at(s3d.box("rung_side_r", 24, 470, 24), x=190, y=-14, z=130), *WALNUT),
    )

    # chamfered padded oatmeal seat cushion, seat top z=460
    cushion = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("seat_cushion", 472, 452, 65), y=-20, z=394),
                    18, "top"),
        *FABRIC)

    # curved padded back panel z=610..840 (chamfered top edge for the curve)
    back = s3d.at(s3d.box("back_panel", 440, 65, 230), y=218, z=610)
    back = s3d.material(s3d.chamfer(back, 28, "top"), *FABRIC)

    return s3d.assembly("dining_chair_upholstered_walnut", leg_fl, leg_fr, body,
                        cushion, back)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_chair_upholstered_walnut.glb")
