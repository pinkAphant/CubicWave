"""Sit-down personal watercraft jet ski seated at z=0."""
import sand3d as s3d

PINK = ("plastic", "#D8428A")
CREAM = ("plastic", "#EAE8E0")
LEATHER = ("leather", "#242628")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # V-hull lower keel seated at z=0
    hull = s3d.at(s3d.material(s3d.wedge("jetski_hull", 1040, 2680, 420, top=760), *PINK), z=0)
    parts.append(hull)

    # Cream upper deck & straddle seat
    deck = s3d.at(s3d.material(s3d.box("jetski_deck", 920, 1480, 120), *CREAM), y=-180, z=420)
    seat = s3d.at(s3d.material(s3d.box("straddle_seat", 420, 1120, 140), *LEATHER), y=-220, z=540)
    parts.extend([deck, seat])

    # Steering cowl + handlebars on revolute joint
    cowl = s3d.at(s3d.material(s3d.box("steering_cowl", 560, 420, 260), *PINK), y=620, z=540)
    with s3d.facets(8):
        bar_l = s3d.at(s3d.material(s3d.cylinder("grip_l", 44, 180), *RUBBER), x=-340, y=540, z=780, ry=90)
        bar_r = s3d.at(s3d.material(s3d.cylinder("grip_r", 44, 180), *RUBBER), x=340, y=540, z=780, ry=90)
        crossbar = s3d.at(s3d.material(s3d.cylinder("handlebar_cross", 36, 680), *CHROME), y=540, z=780, ry=90)
        mirror_l = s3d.at(s3d.material(s3d.box("mirror_l", 120, 40, 80), *RUBBER), x=-380, y=620, z=860)
        mirror_r = s3d.at(s3d.material(s3d.box("mirror_r", 120, 40, 80), *RUBBER), x=380, y=620, z=860)
    bars = s3d.group("steer_bars_group", bar_l, bar_r, crossbar, mirror_l, mirror_r)
    parts.append(s3d.joint("steer_bars", bars, on=s3d.bbox(cowl, "+Z"), kind="revolute", axis="Z", range=(-35, 35)))
    parts.append(cowl)

    # Rear jet nozzle + intake grate
    with s3d.facets(12):
        nozzle = s3d.at(s3d.material(s3d.tube("jet_nozzle", 220, 150, 260), *CHROME), y=-1340, z=180, rx=90)
        parts.append(nozzle)

    return s3d.assembly("marine_personal_jetski", *parts)
