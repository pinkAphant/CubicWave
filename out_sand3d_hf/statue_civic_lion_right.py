"""Right mirrored municipal recumbent marble lion with orb (1120x2180x1740 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1120, 2180, 1740
PLINTH_H, ORB_D = 620, 240
CONCRETE = ("concrete", "#817E77")
MARBLE = ("marble", "#E8E3D8")
SHADE = ("marble", "#C9C4BA")


def build():
    parts = [
        s3d.material(s3d.chamfer(s3d.at(s3d.box("lion_plinth_foot", WIDTH, DEPTH, 100), z=0), 18), *CONCRETE),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("lion_plinth_die", 1000, 2060, 460), z=100), 16), *SHADE),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("lion_plinth_cap", WIDTH, DEPTH, 60), z=560), 12), *MARBLE),
    ]
    with s3d.facets(8):
        body = s3d.loft("recumbent_lion_body",
                        s3d.at(s3d.ellipse(650, 1060), y=170, z=620),
                        s3d.at(s3d.ellipse(720, 1180), y=130, z=850),
                        s3d.at(s3d.ellipse(590, 930), y=-50, z=1120))
        haunch_l = s3d.at(s3d.sphere("tucked_haunch_l", 470), x=-250, y=500, z=620)
        haunch_r = s3d.at(s3d.sphere("tucked_haunch_r", 470), x=250, y=500, z=620)
        mane_back = s3d.chamfer(s3d.at(s3d.box("broad_angular_mane", 690, 390, 650), y=-410, z=950), 90)
        mane_lower = s3d.chamfer(s3d.at(s3d.box("layered_mane_collar", 770, 300, 190), y=-460, z=900), 45)
        mane_left = s3d.at(s3d.wedge("mane_cheek_layer_l", 180, 280, 430), x=-270, y=-550, z=1080, rz=-10)
        mane_right = s3d.at(s3d.wedge("mane_cheek_layer_r", 180, 280, 430), x=270, y=-550, z=1080, rz=10)
        head = s3d.chamfer(s3d.at(s3d.box("lion_head_turned_left", 440, 390, 390), y=-610, z=1270, rz=-18), 55)
        muzzle = s3d.chamfer(s3d.at(s3d.box("blunt_lion_muzzle", 300, 220, 170), x=-65, y=-825, z=1320, rz=-18), 38)
        nose = s3d.chamfer(s3d.at(s3d.box("lion_nose", 130, 60, 70), x=-100, y=-940, z=1430, rz=-18), 16)
        ear_l = s3d.at(s3d.cone("lion_ear_l", 130, 170, d2=50), x=-150, y=-520, z=1570)
        ear_r = s3d.at(s3d.cone("lion_ear_r", 130, 170, d2=50), x=150, y=-520, z=1570)
        foreleg_left = s3d.at(s3d.box("left_foreleg_extended", 190, 650, 170), x=-210, y=-500, z=624)
        paw_left = s3d.chamfer(s3d.at(s3d.box("left_front_paw", 240, 300, 120), x=-210, y=-820, z=620), 28)
        foreleg_right = s3d.at(s3d.box("right_foreleg_raised_to_orb", 190, 460, 180), x=210, y=-550, z=770, rx=-20)
        orb = s3d.at(s3d.sphere("faceted_marble_orb", ORB_D), x=210, y=-830, z=620)
        paw_right = s3d.chamfer(s3d.at(s3d.box("right_paw_resting_on_orb", 250, 260, 100), x=210, y=-830, z=850), 25)
        tail = s3d.wire("coiled_flank_tail", [(-270, 630, 760), (-440, 660, 700), (-470, 420, 660),
                                              (-410, 180, 670), (-280, 120, 710), (-240, 250, 760)], 70)
        tuft = s3d.at(s3d.cone("tail_tuft", 130, 190, d2=30), x=-240, y=250, z=700, rx=-25)
    parts += [s3d.material(p, *MARBLE) for p in
              (body, haunch_l, haunch_r, mane_back, mane_lower, mane_left, mane_right,
               head, muzzle, foreleg_left, paw_left, foreleg_right, paw_right, tail, tuft, ear_l, ear_r)]
    parts += [s3d.material(nose, *SHADE), s3d.material(orb, *SHADE)]
    return s3d.assembly("statue_civic_lion_right", *parts)
