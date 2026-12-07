"""litter_plastic_bottle_jug — roadside ribbed 2L soda bottle + gallon jug pair (280x180x310 mm).

Tall 8-facet translucent blue `plastic` (#7FB4D8) ribbed bottle (d=108, h=310, revolved rib
profile) with a red `glossy_plastic` (#C03A30) screw cap, leaning against a chamfered white
`plastic` (#E8EAE6) gallon jug (180x180x240) with a cut diagonal corner handle loop and a blue
`glossy_plastic` (#2A5FA8) cap. Dynamic physics prop, 0.6 kg.
"""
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
    # two rib waist-bands keep the profile lean for the tri budget
    pts = [(0, 0), (40, 0), (54, 16), (44, 28), (44, 38), (54, 50),
           (44, 120), (44, 130), (54, 142),
           (54, 230), (22, 282), (22, 288), (0, 288)]
    with s3d.facets(8):
        body = s3d.revolve("soda_bottle_body", s3d.poly(pts))
    return s3d.at(body, x=-86)


def build():
    body_b = s3d.material(bottle(), *BLUE)
    with s3d.facets(6):
        cap_b = s3d.material(s3d.at(s3d.cylinder("soda_bottle_cap", 34, 24), x=-86, z=286), *RED)

    jug = s3d.at(s3d.box("gallon_jug_body", 180, 180, 240), x=50, z=0)
    # vertical handle loop: interior slot near the top corner leaves a 10 mm grip bar above
    notch = s3d.at(s3d.box("jug_handle_notch", 64, 200, 92), x=2, z=138)
    jug = s3d.cut(jug, notch)
    jug = s3d.material(jug, *WHITE)
    with s3d.facets(6):
        cap_j = s3d.material(s3d.at(s3d.cylinder("gallon_jug_cap", 40, 22), x=50, z=238), *CAPBLUE)

    return s3d.assembly("litter_plastic_bottle_jug", body_b, cap_b, jug, cap_j)
