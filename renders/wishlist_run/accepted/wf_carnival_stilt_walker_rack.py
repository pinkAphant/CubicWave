"""Wooden storage rack holding two pairs of parade stilts seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
OAK = ("oak", "#7A4C2A")
LEATHER = ("leather", "#5A3820")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # Open wooden storage rack (640 x 420 x 1450)
    for sx in (-300, 300):
        for sy in (-190, 190):
            parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{sx}_{sy}", 40, 40, 1450), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 640, 420, 36), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_mid", 640, 420, 32), *PINE), z=720))
    parts.append(s3d.at(s3d.material(s3d.box("rack_top", 640, 420, 32), *PINE), z=1418))

    # Two pairs of 1350 mm oak parade stilts seated in the rack
    for i, sx in enumerate((-180, -60, 60, 180)):
        stilt = s3d.at(s3d.material(s3d.box(f"parade_stilt_{i}", 36, 36, 1350), *OAK), x=sx, y=0, z=36)
        parts.append(stilt)
        # Leather foot strap & steel footplate
        parts.append(s3d.at(s3d.material(s3d.box(f"footplate_{i}", 110, 140, 16), *STEEL), x=sx, y=-20, z=36))
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{i}", 44, 44, 24), *LEATHER), x=sx, y=0, z=320))

    return s3d.assembly("wf_carnival_stilt_walker_rack", *parts)
