"""Dungeon Winch & Chain Frame 1040x2160x940 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#5E3E28")
STEEL = ("steel", "#383E46")
CHAIN = ("steel", "#4C525A")


def build():
    parts = []
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_{sx}", 120, 120, 760), *OAK), x=sx, y=-920, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_b_{sx}", 120, 120, 760), *OAK), x=sx, y=920, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 90, 2160, 90), *OAK), x=sx, y=0, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("bed_slab", 840, 2040, 60), *OAK), z=780))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("windlass_roller", 140, 960), *STEEL), x=-480, y=-680, z=860, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("wrist_chain_l", 140, 24), *CHAIN), x=-220, y=-200, z=840))
        parts.append(s3d.at(s3d.material(s3d.torus("wrist_chain_r", 140, 24), *CHAIN), x=220, y=-200, z=840))
    return s3d.assembly("crypt_torture_rack_frame", *parts)
