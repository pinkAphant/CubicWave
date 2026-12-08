"""Wooden Dutch-style mini garden windmill stake with 4 rotating lattice sails."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
SKY_BLUE = ("painted_metal", "#38BDF8")
CREAM = ("painted_metal", "#F8FAFC")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(8):
        # Oak post seated at z=0
        post = s3d.at(s3d.material(s3d.cylinder("oak_post", 44, 760), *OAK), z=0)
        parts.append(post)

        # Octagonal mill tower (z=760..980)
        tower = s3d.at(s3d.material(s3d.cylinder("mill_tower", 180, 220), *SKY_BLUE), z=760)
        parts.append(tower)

        # Conical roof cap (z=980..1180)
        roof = s3d.at(s3d.material(s3d.cone("mill_roof", 220, 200, d2=24), *CREAM), z=980)
        parts.append(roof)

    # 4 rotating lattice sails on rotor_spin joint
    sail_parts = []
    for i, (sx, sy, rx, ry) in enumerate((
        (0, -115, 90, 0),
        (0, 115, 90, 0),
        (-115, 0, 0, 90),
        (115, 0, 0, 90),
    )):
        sail = s3d.at(
            s3d.material(s3d.box(f"sail_blade_{i}", 76, 12, 220), *CREAM),
            x=sx, y=sy, z=870, rx=rx, ry=ry,
        )
        sail_parts.append(sail)

    rotor_group = s3d.group("rotor_group", *sail_parts)
    parts.append(s3d.at(rotor_group, y=-100, z=870))
    s3d.joint("rotor_spin", rotor_group, on=s3d.bbox(post, "-Y"), kind="revolute", axis="Y", range=(0, 360))

    return s3d.assembly("easter_windmill_tulip_stake", *parts)
