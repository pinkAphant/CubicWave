"""Graceful faceted pondside heron with reed braces, 820 x 960 x 2180 mm."""
import sand3d as s3d

MARBLE = ("marble", "#E7E3D9")
MARBLE_SHADE = ("marble", "#C8C8C0")
CONCRETE = ("concrete", "#777E7C")


def build():
    parts = []
    with s3d.facets(8):
        octagon = s3d.poly([(-314, -480), (314, -480), (410, -186), (410, 186),
                            (314, 480), (-314, 480), (-410, 186), (-410, -186)])
        parts.append(s3d.material(s3d.at(s3d.extrude("octagonal_pondside_plinth", octagon, 440), z=0), *MARBLE))
        parts.append(s3d.material(s3d.at(s3d.extrude("concrete_pond_inset", s3d.ellipse(690, 800), 120), z=440), *CONCRETE))
        for i, (x, y, h) in enumerate(((-180, 80, 660), (-105, 150, 770), (140, 120, 720), (220, 30, 590))):
            reed = s3d.at(s3d.cylinder(f"vertical_marble_reed_{i}", 55, h), x=x, y=y, z=560)
            parts.append(s3d.material(reed, *MARBLE_SHADE))
        standing = s3d.wire("slender_standing_leg", [(0, 20, 560), (15, 10, 850), (-5, 0, 1210)], 82)
        tucked = s3d.wire("tucked_up_second_leg", [(80, 40, 1230), (150, 65, 1030), (65, 95, 970), (25, 70, 1060)], 72)
        parts.extend((s3d.material(standing, *MARBLE), s3d.material(tucked, *MARBLE_SHADE)))

        torso = s3d.loft("plump_teardrop_faceted_torso",
            s3d.at(s3d.circle(130), y=30, z=1160),
            s3d.at(s3d.ellipse(390, 470), y=45, z=1280),
            s3d.at(s3d.ellipse(450, 520), y=30, z=1430),
            s3d.at(s3d.ellipse(290, 350), y=-30, z=1560),
            s3d.at(s3d.circle(120), y=-80, z=1580))
        parts.append(s3d.material(torso, *MARBLE))

    for sx in (-1, 1):
        wing_profile = [(0, 0), (125, 70), (155, 260), (70, 390), (-35, 300), (-60, 100)]
        wing = s3d.at(s3d.extrude(f"folded_wing_plate_{sx}", s3d.poly(wing_profile), 45), rx=90, rz=sx * 90,
                      x=sx * 205, y=60, z=1190)
        parts.append(s3d.material(wing, *MARBLE_SHADE))
    with s3d.facets(8):
        neck = s3d.wire("sweeping_s_curved_neck", [(0, -90, 1510), (-40, -160, 1660), (-20, -120, 1790),
                                                  (45, -45, 1870), (35, -120, 1990)], 112)
        parts.append(s3d.material(neck, *MARBLE))
        head = s3d.at(s3d.sphere("sleek_faceted_heron_head", 190), x=35, y=-120, z=1950)
        parts.append(s3d.material(head, *MARBLE))
        crest = s3d.wire("sleek_crest_plume", [(40, -50, 1990), (30, 80, 2010), (10, 190, 1970)], 42)
        parts.append(s3d.material(crest, *MARBLE_SHADE))
    beak = s3d.loft("long_pointed_dagger_beak",
        s3d.at(s3d.polygon(4, 105), x=35, y=-130, z=1990),
        s3d.at(s3d.polygon(4, 75), x=35, y=-190, z=2080),
        s3d.at(s3d.polygon(4, 12), x=35, y=-240, z=2180))
    parts.append(s3d.material(beak, *MARBLE_SHADE))
    return s3d.assembly("statue_marble_heron", *parts)
