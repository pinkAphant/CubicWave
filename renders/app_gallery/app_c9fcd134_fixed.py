"""Weathered oak grandfather clock with arched bonnet, brass pendulum, and glass dial door."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
BRASS = ("brass", "#D4A843")
GLASS = ("glass", "#CFE8F0")
DIAL = ("ceramic", "#F4EFE4")
DARK = ("walnut", "#2E1C10")

WIDTH = 500
DEPTH = 320
HEIGHT = 1950


def build():
    parts = []
    # Stepped oak plinth base (z=0..140)
    plinth_1 = s3d.at(s3d.material(s3d.box("plinth_base_1", WIDTH, DEPTH, 60), *OAK), z=0)
    plinth_2 = s3d.at(s3d.material(s3d.box("plinth_base_2", WIDTH - 24, DEPTH - 24, 80), *OAK), z=60)
    parts.extend([plinth_1, plinth_2])

    # Lower trunk with recessed pendulum bay (z=140..1120)
    trunk_l = s3d.at(s3d.material(s3d.box("trunk_pilaster_l", 44, DEPTH - 40, 980), *OAK), x=-(WIDTH // 2 - 22), z=140)
    trunk_r = s3d.at(s3d.material(s3d.box("trunk_pilaster_r", 44, DEPTH - 40, 980), *OAK), x=WIDTH // 2 - 22, z=140)
    trunk_back = s3d.at(s3d.material(s3d.box("trunk_back", WIDTH - 88, 32, 980), *OAK), y=DEPTH // 2 - 16, z=140)
    trunk_top = s3d.at(s3d.material(s3d.box("trunk_cornice", WIDTH, DEPTH - 20, 44), *OAK), z=1080)
    parts.extend([trunk_l, trunk_r, trunk_back, trunk_top])

    # Brass pendulum bob & weights inside bay
    with s3d.facets(8):
        pend_rod = s3d.at(s3d.material(s3d.cylinder("pendulum_rod", 14, 740), *BRASS), y=40, z=340)
        pend_bob = s3d.at(s3d.material(s3d.cylinder("pendulum_bob", 110, 24), *BRASS), y=40, z=320)
        weight_l = s3d.at(s3d.material(s3d.cylinder("weight_left", 48, 160), *BRASS), x=-60, y=80, z=680)
        weight_r = s3d.at(s3d.material(s3d.cylinder("weight_right", 48, 160), *BRASS), x=60, y=80, z=680)
        cord_l = s3d.at(s3d.material(s3d.cylinder("weight_cord_left", 10, 240), *BRASS), x=-60, y=80, z=840)
        cord_r = s3d.at(s3d.material(s3d.cylinder("weight_cord_right", 10, 240), *BRASS), x=60, y=80, z=840)
        parts.extend([pend_rod, pend_bob, weight_l, weight_r, cord_l, cord_r])

    # Upper hood with arched bonnet (z=1124..1950)
    hood_l = s3d.at(s3d.material(s3d.box("hood_pilaster_l", 44, DEPTH - 40, 560), *OAK), x=-(WIDTH // 2 - 22), z=1124)
    hood_r = s3d.at(s3d.material(s3d.box("hood_pilaster_r", 44, DEPTH - 40, 560), *OAK), x=WIDTH // 2 - 22, z=1124)
    hood_back = s3d.at(s3d.material(s3d.box("hood_back", WIDTH - 88, 32, 560), *OAK), y=DEPTH // 2 - 16, z=1124)
    hood_cornice = s3d.at(s3d.material(s3d.box("hood_cornice", WIDTH, DEPTH - 20, 44), *OAK), z=1684)
    parts.extend([hood_l, hood_r, hood_back, hood_cornice])

    # Arched bonnet crown (z=1728..1950)
    arch_base = s3d.at(s3d.material(s3d.box("bonnet_arch_base", WIDTH - 40, DEPTH - 60, 120), *OAK), z=1728)
    with s3d.facets(8):
        arch_crown = s3d.at(s3d.material(s3d.cylinder("bonnet_arch_crown", 220, DEPTH - 80), *OAK), y=(DEPTH - 80) // 2, z=1840, rx=90)
        parts.extend([arch_base, arch_crown])

    # Ceramic clock dial + brass bezel + glass door pane
    dial_plate = s3d.at(s3d.material(s3d.box("clock_dial_plate", 180, 20, 180), *DIAL), y=-90, z=1320)
    bezel = s3d.at(s3d.material(s3d.box("clock_bezel", 204, 16, 204), *BRASS), y=-102, z=1308)
    glass_pane = s3d.at(s3d.material(s3d.box("glass_door_pane", 190, 10, 190), *GLASS), y=-112, z=1315)
    dial_rail = s3d.at(s3d.material(s3d.box("clock_dial_rail", WIDTH - 88, 20, 40), *OAK), y=-70, z=1390)
    parts.extend([dial_rail, dial_plate, bezel, glass_pane])

    return s3d.assembly("app_c9fcd134_fixed", *parts)
