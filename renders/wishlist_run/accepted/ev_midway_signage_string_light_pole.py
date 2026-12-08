"""Stylized low-poly midway festoon string-light pole with twin cross-arms."""
import sand3d as s3d

CONCRETE = ("concrete", "#828482")
STEEL = ("steel", "#383E45")
LIGHT = ("light", "#FFD878")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 48.0},
    "root_extras": {"propRole": "midway_signage_string_light_pole", "socketType": "sidewalk", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("body", 520, 220), *CONCRETE), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("steel_pole", 96, 2780), *STEEL), z=220)
        parts.extend([base, pole])

    # Twin cross-arms at z=2600 and z=2820
    arm_1 = s3d.at(s3d.material(s3d.box("cross_arm_1", 520, 48, 48), *STEEL), z=2600)
    arm_2 = s3d.at(s3d.material(s3d.box("cross_arm_2", 48, 520, 48), *STEEL), z=2820)
    parts.extend([arm_1, arm_2])

    with s3d.facets(6):
        for i, (gx, gy, gz) in enumerate([
            (-220, 0, 2540), (220, 0, 2540),
            (0, -220, 2760), (0, 220, 2760),
            (0, 0, 2920),
        ]):
            bulb = s3d.at(s3d.material(s3d.sphere(f"festoon_globe_{i}", 80), *LIGHT), x=gx, y=gy, z=gz)
            parts.append(bulb)

    return s3d.assembly("ev_midway_signage_string_light_pole", *parts)
