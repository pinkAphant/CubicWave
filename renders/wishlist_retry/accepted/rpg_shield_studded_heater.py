"""Iron-Studded Heater Shield 540x130x680 mm seated at z=0."""
import sand3d as s3d

PAINTED = ("painted_metal", "#244478")
STEEL = ("steel", "#B8C2CC")


def build():
    parts = []
    # Classic flat-top heater shield body (540 x 680 x 24)
    shield_prof = s3d.poly([
        (-270, 340), (270, 340), (270, 40), (0, -340), (-270, 40),
    ])
    body = s3d.at(s3d.extrude("heater_shield_body", shield_prof, 24), rx=90, y=12, z=340)
    parts.append(s3d.material(body, *PAINTED))

    # Steel edge studs along top rim and central cross boss
    with s3d.facets(8):
        for sx in (-220, -110, 0, 110, 220):
            stud = s3d.at(s3d.cylinder(f"rim_stud_{sx}", 26, 18), x=sx, y=-10, z=640, rx=90)
            parts.append(s3d.material(stud, *STEEL))
        boss = s3d.at(s3d.sphere("cross_boss", 110), y=-12, z=340)
        parts.append(s3d.material(boss, *STEEL))

    return s3d.assembly("rpg_shield_studded_heater", *parts)
