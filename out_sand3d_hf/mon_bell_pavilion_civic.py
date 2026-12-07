"""mon_bell_pavilion_civic — 3000x3000x4100 mm open-air civic peace bell pavilion.

Two-stepped concrete plinth, four walnut corner posts with heavy tie-beams, a
copper-sheathed hip roof, and a flared 12-facet brass temple bell hung from a
walnut yoke on a real revolute joint (bell_swing, axis X) with a steel clapper.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8f8f88")
WALNUT = ("walnut", "#4f3520")
COPPER = ("copper", "#9c6a3c")
BRASS = ("brass", "#a8873c")
STEEL = ("steel", "#4c525a")


def build():
    step_lo = s3d.material(s3d.at(s3d.box("plinth_step_low", 3000, 3000, 200), z=0), *CONCRETE)
    step_hi = s3d.material(s3d.at(s3d.box("plinth_step_high", 2600, 2600, 140), z=200), *CONCRETE)

    # four walnut corner posts z=340..2600
    posts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = s3d.at(s3d.box(f"corner_post_{sx}_{sy}", 200, 200, 2260),
                       x=sx * 1150, y=sy * 1150, z=340)
            posts.append(s3d.material(p, *WALNUT))

    # heavy top tie-beams along X over the post pairs
    ties = []
    for sy in (-1, 1):
        t = s3d.at(s3d.box(f"tie_beam_{sy}", 2700, 220, 200), y=sy * 1150, z=2580)
        ties.append(s3d.material(t, *WALNUT))

    # walnut yoke beam spanning between the tie-beams over the bell
    yoke = s3d.material(
        s3d.at(s3d.box("bell_yoke_beam", 220, 2540, 170), y=0, z=2780), *WALNUT)

    # copper-sheathed 4-slope hip roof with flared eaves, z=2800..4100
    eave = s3d.loft(
        "roof_eave_flare",
        s3d.at(s3d.rect(2980, 2980), z=2800),
        s3d.at(s3d.rect(2820, 2820), z=2960),
    )
    hip = s3d.loft(
        "roof_hip",
        s3d.at(s3d.rect(2820, 2820), z=2960),
        s3d.at(s3d.rect(260, 260), z=4100),
    )
    ridge = s3d.at(s3d.box("roof_ridge_cap", 420, 420, 56), z=4040)
    roof = [s3d.material(eave, *COPPER), s3d.material(hip, *COPPER), s3d.material(ridge, *COPPER)]

    # flared 12-facet aged brass temple bell (h=1020, d=880) hung under the yoke
    bell_profile = [
        (0, 1020), (150, 1010), (250, 940), (330, 780), (395, 540),
        (432, 300), (440, 120), (440, 0), (0, 0),
    ]
    with s3d.facets(12):
        bell = s3d.revolve("temple_bell", s3d.poly(bell_profile))
    bell = s3d.at(bell, z=1760)
    bell = s3d.material(bell, *BRASS)

    # steel clapper on its rod inside the bell mouth
    rod = s3d.at(s3d.cylinder("clapper_rod", 34, 760), z=2020)
    with s3d.facets(8):
        ball = s3d.at(s3d.sphere("clapper_ball", 150), z=1940)
    clapper = s3d.group("bell_clapper", s3d.material(rod, *STEEL), s3d.material(ball, *STEEL))

    bell_link = s3d.group("bell_leaf", bell, clapper)
    s3d.joint("bell_swing", bell_link, on=s3d.bbox(yoke, "-Z"),
              kind="revolute", axis="X", range=(-40, 40))

    return s3d.assembly(
        "mon_bell_pavilion_civic",
        step_lo, step_hi, *posts, *ties, yoke, *roof, bell_link,
    )
