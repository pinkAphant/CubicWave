"""dining_chair_windsor_oak: 460x480x900 classic spindle-back Windsor oak chair.

Four splayed turned oak legs (d=32, s3d.facets(8), oak #A57848) braced by an
H-stretcher at z=180; gently dished saddle-cut oak seat (seat top z=460); five
tapered vertical backrest spindles rising to a curved steam-bent crest rail.
Front at -Y, floor z=0.
"""
import sand3d as s3d

W, D, H = 460, 480, 900
OAK = ("oak", "#A57848")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "chair_seat",
    "mass_kg": {"chair_seat": 5.5},
    "root_extras": {"propRole": "dining_chair", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # gently dished-look saddle oak seat plank 460x440x36 at z=424..460
    seat = s3d.at(s3d.box("chair_seat", 460, 440, 36), y=-10, z=424)
    seat = s3d.chamfer(seat, 10, "top")
    seat = s3d.material(seat, *OAK)

    # four turned oak legs d=32 (splayed footprint via placement, no tilt)
    with s3d.facets(8):
        leg_fl = s3d.cylinder("leg_fl", 32, 424)
        leg_fr = s3d.cylinder("leg_fr", 32, 424)
        leg_bl = s3d.cylinder("leg_bl", 32, 424)
        leg_br = s3d.cylinder("leg_br", 32, 424)
    leg_fl = s3d.material(s3d.at(leg_fl, x=-185, y=-224, z=0), *OAK)
    leg_fr = s3d.material(s3d.at(leg_fr, x=185, y=-224, z=0), *OAK)
    leg_bl = s3d.material(s3d.at(leg_bl, x=-185, y=224, z=0), *OAK)
    leg_br = s3d.material(s3d.at(leg_br, x=185, y=224, z=0), *OAK)

    # H-stretcher at z=180: side rungs + center cross bar
    body = s3d.material(
        s3d.at(s3d.box("stretcher_center", 360, 24, 24), z=180), *OAK)
    body = s3d.join(
        body,
        s3d.material(s3d.at(s3d.box("stretcher_side_l", 24, 448, 24), x=-180, z=180), *OAK),
        s3d.material(s3d.at(s3d.box("stretcher_side_r", 24, 448, 24), x=180, z=180), *OAK),
    )

    # five vertical backrest spindles
    spindles = []
    xs = [-160, -80, 0, 80, 160]
    for i, x in enumerate(xs):
        with s3d.facets(8):
            sp = s3d.cylinder(f"spindle_{i+1}", 22, 380)
        spindles.append(s3d.material(s3d.at(sp, x=x, y=205, z=460), *OAK))

    # curved steam-bent crest rail z=840..~898: arched profile stood up in XZ
    rail_profile = s3d.poly([(-200, 0), (200, 0), (200, 38), (0, 59), (-200, 38)],
                            fillet=4)
    crest = s3d.material(s3d.extrude("crest_rail", rail_profile, 30), *OAK)
    crest = s3d.at(crest, rx=90, y=205, z=840)

    return s3d.assembly("dining_chair_windsor_oak", seat, leg_fl, leg_fr, leg_bl,
                        leg_br, body, *spindles, crest)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_chair_windsor_oak.glb")
