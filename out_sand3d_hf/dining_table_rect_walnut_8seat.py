"""dining_table_rect_walnut_8seat: 2240x1020x760 formal mid-century walnut table.

Four gently splayed tapered walnut legs (d=62, s3d.facets(10), walnut #5A3A21)
joined to a sculpted chamfered trestle beam via corner mount blocks (clear knee
height 650mm), supporting a sleek knife-edge chamfered walnut top
(2240x1020x38 at z=722..760).
"""
import sand3d as s3d

W, D, H = 2240, 1020, 760
WALNUT = ("walnut", "#5A3A21")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "table_body",
    "mass_kg": {"table_body": 55.0},
    "root_extras": {"propRole": "dining_table", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # four gently splayed tapered walnut legs d=62 (wider at the floor)
    legs = []
    for i, (x0, y0) in enumerate([(-980, -420), (980, -420), (-980, 420), (980, 420)]):
        with s3d.facets(10):
            leg = s3d.loft(
                f"leg_{i+1}",
                s3d.at(s3d.circle(70), z=0),
                s3d.at(s3d.circle(62), z=300),
                s3d.at(s3d.circle(54), z=650),
            )
        legs.append(s3d.material(s3d.at(leg, x=x0, y=y0, z=0), *WALNUT))

    # sculpted chamfered trestle: center beam + two end crossbars spanning
    # front-to-back through the splayed leg tops, fused into one walnut solid
    beam = s3d.at(s3d.box("trestle_beam", 2040, 120, 90), z=620)
    beam = s3d.chamfer(beam, 22, "all")
    beam = s3d.material(beam, *WALNUT)
    body = s3d.join(
        beam,
        s3d.material(s3d.at(s3d.box("trestle_end_l", 110, 860, 110), x=-985, z=615), *WALNUT),
        s3d.material(s3d.at(s3d.box("trestle_end_r", 110, 860, 110), x=985, z=615), *WALNUT),
    )

    # sleek knife-edge chamfered walnut top 2240x1020x38 at z=722..760
    top = s3d.at(s3d.box("table_top", 2240, 1020, 38), z=722)
    top = s3d.chamfer(top, 16, "top")
    top = s3d.material(top, *WALNUT)

    return s3d.assembly("dining_table_rect_walnut_8seat", *legs, body, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_table_rect_walnut_8seat.glb")
