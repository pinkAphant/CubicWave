"""cryo_dewar_flask_tank — 520x520x1380 mm stainless liquid-nitrogen Dewar cryo-tank on caster ring."""
import sand3d as s3d

STEEL = ("brushed_steel", "#AEB4BA")
COPPER = ("copper", "#C67B48")
BRASS = ("brass", "#C49A42")
RUBBER = ("rubber", "#26282C")


def build():
    with s3d.facets(18):
        # caster ring at z=0
        ring = s3d.at(s3d.material(s3d.tube("caster_ring", 480, 400, 60), *RUBBER), z=0)
        # insulated cylinder body z=60..1180
        body = s3d.at(s3d.material(s3d.cylinder("dewar_body", 520, 1120), *STEEL), z=60)
        # top dome cap z=1180..1240
        cap = s3d.at(s3d.material(s3d.dome("dewar_cap", 520, 60), *STEEL), z=1180)
        # copper vaporizer coil crown z=1240..1380
        crown = s3d.at(s3d.material(s3d.tube("vaporizer_crown", 300, 220, 140), *COPPER), z=1240)
        crown_cap = s3d.at(s3d.material(s3d.cylinder("crown_cap", 320, 20), *COPPER), z=1360)
        # brass pressure gauge on front face
        gauge = s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 90, 40), *BRASS),
                       y=-250, z=900, rx=90)
        # frost-vent valve on side
        vent = s3d.at(s3d.material(s3d.cylinder("frost_vent", 60, 80), *BRASS),
                      x=250, z=700, ry=90)
    return s3d.assembly("cryo_dewar_flask_tank", ring, body, cap, crown, crown_cap, gauge, vent)
