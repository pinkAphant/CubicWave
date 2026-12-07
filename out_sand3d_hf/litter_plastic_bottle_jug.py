"""litter_plastic_bottle_jug — roadside ribbed 2L soda bottle + gallon jug pair (280x180x310 mm)."""
import sand3d as s3d

BLUE = ("plastic", "#7FB4D8")
WHITE = ("plastic", "#E8EAE6")
RED = ("glossy_plastic", "#C03A30")
CAPBLUE = ("glossy_plastic", "#2A5FA8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "soda_bottle_body",
    "mass_kg": {"soda_bottle_body": 0.6},
    "root_extras": {"propRole": "litter_plastic_bottle_jug", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def bottle():
    pts = [
        (0, 0), (40, 0), (54, 16), (44, 28), (44, 38), (54, 50),
        (44, 120), (44, 130), (54, 142),
        (54, 230), (22, 282), (22, 288), (0, 288),
    ]
    with s3d.facets(6):
        body = s3d.revolve("soda_bottle_body", s3d.poly(pts))
    return s3d.at(body, x=-86)


def build():
    body_b = s3d.material(bottle(), *BLUE)
    with s3d.facets(6):
        cap_b = s3d.material(s3d.at(s3d.cylinder("soda_bottle_cap", 34, 24), x=-86, z=286), *RED)

    jug = s3d.at(s3d.chamfer(s3d.box("gallon_jug_body", 168, 180, 238), 26), x=38, z=0)
    jug = s3d.material(jug, *WHITE)
    with s3d.facets(5):
        handle = s3d.material(
            s3d.wire("gallon_jug_handle", [(98, 0, 212), (130, 0, 198), (130, 0, 152), (112, 0, 140)], 20),
            *WHITE,
        )
    with s3d.facets(6):
        cap_j = s3d.material(s3d.at(s3d.cylinder("gallon_jug_cap", 44, 24), x=38, z=234), *CAPBLUE)

    return s3d.assembly("litter_plastic_bottle_jug", body_b, cap_b, jug, handle, cap_j)
