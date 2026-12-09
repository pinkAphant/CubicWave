"""Classic crimson enamel kettle grill with tripod legs, wheels, and hinged dome lid."""
import sand3d as s3d

STEEL = ("steel", "#B0B8C0")
RUBBER = ("rubber", "#1E2024")
RED = ("painted_metal", "#C82228")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"kettle_wheel_{sx}", 180, 48), *RUBBER), x=sx * 286, y=120, z=90, ry=90)
            parts.append(wheel)
        for i, (lx, ly) in enumerate(((-220, -180), (220, -180), (0, 220))):
            leg = s3d.at(s3d.material(s3d.cylinder(f"kettle_leg_{i}", 24, 420), *STEEL), x=lx, y=ly, z=0)
            parts.append(leg)

    ash_pan = s3d.at(s3d.material(s3d.box("ash_catcher_pan", 420, 420, 40), *STEEL), z=400)
    parts.append(ash_pan)

    with s3d.facets(12):
        bowl = s3d.at(s3d.material(s3d.dome("kettle_bowl", 560, 180), *RED), z=440)
        parts.append(bowl)

    with s3d.facets(12):
        lid_dome = s3d.at(s3d.material(s3d.dome("kettle_lid_dome", 560, 160), *RED), z=620)
        vent = s3d.at(s3d.material(s3d.cylinder("lid_vent_cap", 60, 40), *BRASS), x=120, z=780)
        lid_grp = s3d.group("kettle_lid_group", lid_dome, vent)
        s3d.joint("kettle_lid_lift", lid_grp, on=s3d.bbox(bowl, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
        parts.append(lid_grp)

    return s3d.assembly("sd_bbq_smoker_kettle_charcoal_red", *parts)
