"""Iron-Studded Heater Shield 540x130x680 mm seated at z=0."""
import sand3d as s3d

PAINTED = ("painted_metal", "#244478")
STEEL = ("steel", "#B8C2CC")


def build():
    parts = []
    # Classic flat-top heater shield body (540 x 680 x 24)
    shield = s3d.at(s3d.material(s3d.box("heater_shield_body", 540, 24, 680), *PAINTED), y=12, z=0)
    parts.append(shield)

    # Central cross boss (vertical + horizontal bars)
    v_bar = s3d.at(s3d.material(s3d.box("cross_boss_v", 64, 20, 420), *STEEL), y=-10, z=130)
    h_bar = s3d.at(s3d.material(s3d.box("cross_boss_h", 380, 20, 64), *STEEL), y=-10, z=310)
    parts.extend([v_bar, h_bar])

    # Steel edge studs along top and bottom
    with s3d.facets(6):
        for sx in (-220, -110, 0, 110, 220):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stud_t_{sx}", 28, 18), *STEEL), x=sx, y=-12, z=640, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stud_b_{sx}", 28, 18), *STEEL), x=sx, y=-12, z=40, rx=90))
    return s3d.assembly("rpg_shield_studded_heater", *parts)
