"""L-shaped tufted velvet nightclub VIP sofa with brass plinth base and 4 throw pillows."""
import sand3d as s3d

VELVET = ("velvet", "#6A1C38")
BRASS = ("brass", "#D4A83A")
PILLOW_A = ("velvet", "#C99B3E")
PILLOW_B = ("velvet", "#E8D5B5")


def build():
    parts = []
    # Brass plinth base (2400 x 1650 x 120 at z=0)
    plinth = s3d.at(s3d.material(s3d.box("brass_plinth_base", 2400, 1650, 120), *BRASS), z=0)
    parts.append(plinth)

    # Main back seat (2400 x 760 x 320 at y=445, z=120..440)
    seat_back = s3d.at(s3d.material(s3d.box("velvet_main_seat", 2400, 760, 320), *VELVET), y=445, z=120)
    # Left chaise extension (760 x 890 x 320 at x=-820, y=-380, z=120..440)
    chaise = s3d.at(s3d.material(s3d.box("velvet_chaise_seat", 760, 890, 320), *VELVET), x=-820, y=-380, z=120)
    # Backrest (2400 x 220 x 380 at y=715, z=440..820)
    backrest = s3d.at(s3d.material(s3d.box("velvet_backrest", 2400, 220, 380), *VELVET), y=715, z=440)
    # Left armrest (220 x 1430 x 320 at x=-1090, y=110, z=440..760)
    arm_l = s3d.at(s3d.material(s3d.box("velvet_armrest_left", 220, 1430, 320), *VELVET), x=-1090, y=110, z=440)
    # Right armrest (220 x 760 x 320 at x=1090, y=445, z=440..760)
    arm_r = s3d.at(s3d.material(s3d.box("velvet_armrest_right", 220, 760, 320), *VELVET), x=1090, y=445, z=440)
    parts.extend([seat_back, chaise, backrest, arm_l, arm_r])

    # 4 throw pillows seated on main seat (z=440..680)
    for i, (px, mat) in enumerate([(-420, PILLOW_A), (-140, PILLOW_B), (140, PILLOW_A), (420, PILLOW_B)]):
        pil = s3d.at(s3d.material(s3d.box(f"throw_pillow_{i+1}", 240, 120, 240), *mat), x=px, y=520, z=440)
        parts.append(pil)

    return s3d.assembly("ev_vip_lounge_velvet_vip_sectional", *parts)
