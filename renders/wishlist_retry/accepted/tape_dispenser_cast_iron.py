"""Heavy weighted desktop tape dispenser with serrated tear blade."""
import sand3d as s3d

BODY = ("painted_metal", "#2C3038")
STEEL = ("steel", "#B6BEC6")
TAPE = ("plastic", "#DCEEF5")


def build():
    base = s3d.at(s3d.material(s3d.box("dispenser_base", 148, 68, 16), *BODY), z=0)
    back = s3d.at(s3d.material(s3d.box("dispenser_back_wall", 148, 12, 60), *BODY), y=28, z=16)
    hub = s3d.at(s3d.material(s3d.box("dispenser_hub", 12, 44, 48), *BODY), x=-52, z=16)
    blade = s3d.at(s3d.material(s3d.box("serrated_tear_blade", 12, 44, 10), *STEEL), x=68, z=54)
    with s3d.facets(12):
        roll = s3d.at(s3d.material(s3d.cylinder("clear_tape_roll", 56, 42), *TAPE), x=-42, y=-21, z=44, rx=90)
    return s3d.assembly("tape_dispenser_cast_iron", base, back, hub, blade, roll)
