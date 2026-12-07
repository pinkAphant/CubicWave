"""Roaring upright faceted bronze grizzly on a stepped rock cairn (1320x1280x2740 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1320, 1280, 2740
CAIRN_H = 680
ROCK = ("rock", "#686A62")
CONCRETE = ("concrete", "#858079")
COPPER = ("copper", "#426B5D")
DARK = ("copper", "#203B34")
BRASS = ("brass", "#B68B43")


def build():
    low_profile = [(-660, -500), (-430, -640), (430, -640), (660, -500), (660, 500),
                   (430, 640), (-430, 640), (-660, 500)]
    high_profile = [(-540, -430), (-350, -540), (350, -540), (540, -430), (540, 430),
                    (350, 540), (-350, 540), (-540, 430)]
    parts = [
        s3d.material(s3d.extrude("polygonal_cairn_foot", s3d.poly(low_profile), 130), *CONCRETE),
        s3d.material(s3d.loft("faceted_rock_cairn",
                              s3d.at(s3d.poly(high_profile), z=130),
                              s3d.at(s3d.poly([(int(x * 0.74), int(y * 0.74)) for x, y in high_profile]), z=680)), *ROCK),
    ]
    with s3d.facets(8):
        feet = [s3d.chamfer(s3d.at(s3d.box("heavy_hind_paw", 360, 520, 180), x=x, y=-100, z=680), 45)
                for x in (-260, 260)]
        legs = [s3d.at(s3d.cone("powerful_hind_leg", 300, 650, d2=390), x=x, y=80, z=800)
                for x in (-245, 245)]
        hips = s3d.at(s3d.sphere("grizzly_haunch", 780), y=80, z=1130)
        torso = s3d.loft("bulky_upright_bear_torso",
                         s3d.at(s3d.ellipse(690, 570), y=70, z=1320),
                         s3d.at(s3d.ellipse(970, 670), y=70, z=1740),
                         s3d.at(s3d.ellipse(820, 570), y=20, z=2070))
        shoulders = s3d.at(s3d.sphere("hunched_grizzly_shoulders", 760), y=150, z=1830)
        head = s3d.chamfer(s3d.at(s3d.box("roaring_bear_head", 570, 500, 320), y=-80, z=2260), 70)
        ears = [s3d.at(s3d.sphere("small_round_bear_ear", 180), x=x, y=-20, z=2560) for x in (-220, 220)]
    arms = []
    claws = []
    for side in (-1, 1):
        arms.append(s3d.wire("raised_swatting_forelimb", [(side * 370, 30, 1990),
                                                          (side * 520, -80, 2200),
                                                          (side * 480, -280, 2390)], 230))
        with s3d.facets(8):
            arms.append(s3d.at(s3d.sphere("swatting_forepaw", 260), x=side * 480, y=-280, z=2290))
        claws.append(s3d.at(s3d.box("brass_foreclaw_plate", 180, 60, 45), x=side * 480, y=-350, z=2390))
    upper_snout = s3d.chamfer(s3d.at(s3d.box("blocky_upper_roaring_snout", 390, 390, 150), y=-410, z=2400), 35)
    lower_jaw = s3d.chamfer(s3d.at(s3d.box("dropped_lower_jaw", 340, 340, 100), y=-390, z=2240), 30)
    mouth = s3d.at(s3d.box("dark_open_roar_cavity", 280, 160, 80), y=-320, z=2330)
    nose = s3d.chamfer(s3d.at(s3d.box("broad_bear_nose", 240, 90, 90), y=-595, z=2490), 25)
    parts += [s3d.material(p, *COPPER) for p in (*feet, *legs, hips, torso, shoulders, head, *ears, *arms, upper_snout, lower_jaw)]
    parts += [s3d.material(p, *BRASS) for p in claws]
    parts += [s3d.material(mouth, *DARK), s3d.material(nose, *DARK)]
    return s3d.assembly("statue_bronze_bear_upright", *parts)
