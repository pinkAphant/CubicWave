"""Carved forest-spirit owl totem, 960 x 960 x 3450 mm."""
import sand3d as s3d

ROCK = ("rock", "#68645D")
CONCRETE = ("concrete", "#918B80")
WALNUT = ("walnut", "#4A2C20")
OAK = ("oak", "#A06B35")
BIRCH = ("birch", "#D7C49A")
BRASS = ("brass", "#C99B45")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("octagonal_rock_footing", 960, 200), z=0), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("concrete_footing_cap", 820, 120), z=200), *CONCRETE))
    with s3d.facets(10):
        parts.append(s3d.material(s3d.at(s3d.cylinder("walnut_totem_trunk", 580, 1880), z=320), *WALNUT))
        head = s3d.loft("horned_owl_head",
            s3d.at(s3d.circle(500), z=2200),
            s3d.at(s3d.circle(790), z=2380),
            s3d.at(s3d.circle(800), z=2800),
            s3d.at(s3d.circle(610), z=3090),
            s3d.at(s3d.circle(360), z=3200))
        parts.append(s3d.material(head, *WALNUT))

    # Deep stacked chevrons are solid relief, not painted markings.
    for i, z in enumerate((1500, 1740, 1980)):
        chevron = [(-260, 170), (-110, 60), (0, 110), (110, 60), (260, 170),
                   (220, 20), (100, -80), (0, -20), (-100, -80), (-220, 20)]
        wing = s3d.at(s3d.extrude(f"notched_wing_chevron_{i}", s3d.poly(chevron), 70), rx=90, y=-275 + i * 6, z=z)
        parts.append(s3d.material(wing, *(BIRCH if i % 2 == 0 else OAK)))
        for sx in (-1, 1):
            side = s3d.at(s3d.extrude(f"side_wing_notch_{i}_{sx}", s3d.poly([(0, 130), (150, 20), (120, -50), (0, 40)]), 55),
                          rx=90, rz=sx * 90, x=sx * 275, z=z)
            parts.append(s3d.material(side, *OAK))

    mask = s3d.at(s3d.extrude("forest_spirit_lower_mask", s3d.poly([(-220, 180), (0, 250), (220, 180), (170, -60), (0, -210), (-170, -60)]), 90),
                  rx=90, y=-275, z=1040)
    parts.append(s3d.material(mask, *OAK))
    with s3d.facets(8):
        for sx in (-1, 1):
            eye = s3d.at(s3d.cylinder(f"lower_mask_eye_{sx}", 90, 35), rx=90, x=sx * 90, y=-365, z=1160)
            parts.append(s3d.material(eye, *WALNUT))
            socket = s3d.at(s3d.cylinder(f"recessed_eye_socket_{sx}", 300, 45), rx=90, x=sx * 180, y=-385, z=2720)
            parts.append(s3d.material(socket, *OAK))
            ring = s3d.at(s3d.torus(f"concentric_brass_eye_ring_{sx}", 220, 34), rx=90, x=sx * 180, y=-425, z=2720)
            pupil = s3d.at(s3d.cylinder(f"brass_eye_pupil_{sx}", 105, 40), rx=90, x=sx * 180, y=-425, z=2720)
            parts.extend((s3d.material(ring, *BRASS), s3d.material(pupil, *BRASS)))

    beak = s3d.at(s3d.extrude("hooked_beak_wedge", s3d.poly([(-85, 120), (85, 120), (65, -30), (0, -190), (-30, -70)]), 150),
                  rx=90, y=-330, z=2510)
    parts.append(s3d.material(beak, *BIRCH))
    crest_profile = [(0, 0), (105, 45), (245, 450), (100, 390)]
    for sx in (-1, 1):
        pts = [(sx * (x + 115), z + 3000) for x, z in crest_profile]
        crest = s3d.at(s3d.extrude(f"splayed_ear_tuft_{sx}", s3d.poly(pts), 220), rx=90, y=-110)
        parts.append(s3d.material(crest, *OAK))
    return s3d.assembly("statue_owl_totem", *parts)
