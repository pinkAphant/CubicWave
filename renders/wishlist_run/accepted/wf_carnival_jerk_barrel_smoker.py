"""Caribbean split oil-drum jerk-chicken smoker grill seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#26292E")
RUST = ("steel", "#704228")
CHROME = ("chrome", "#D0D6DC")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Angle-iron legs + lower ash shelf
    for sx in (-360, 360):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 420), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ash_shelf", 760, 480, 24), *STEEL), z=160))

    # Split 55-gallon drum smoker body + hinged top lid
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 520, 420), *RUST), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_lid", 536, 64), *STEEL), z=840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_pipe", 110, 220), *STEEL), x=180, z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_cap", 140, 20), *STEEL), x=180, z=1100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_rib_1", 540, 24), *STEEL), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_rib_2", 540, 24), *STEEL), z=720))

    # Side prep shelf + brass thermometer
    parts.append(s3d.at(s3d.material(s3d.box("side_shelf", 320, 260, 24), *STEEL), x=420, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("thermo", 48, 24, 48), *BRASS), x=-260, y=-180, z=640))

    lid_grp = s3d.group("lid_hinge_grp", parts[4], parts[5], parts[6])
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(parts[3], "+Y+Z"), kind="revolute", axis="X", range=(0, 95))

    return s3d.assembly("wf_carnival_jerk_barrel_smoker", *parts[:4], *parts[7:], lid_grp)
