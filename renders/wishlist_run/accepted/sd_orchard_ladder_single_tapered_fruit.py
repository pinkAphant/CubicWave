"""Single-pole tapered fruit-picker ladder with eight rungs and burlap garland."""
import sand3d as s3d

OAK = ("oak", "#6B472B")
BURLAP = ("fabric", "#B84824")


def build():
    parts = []
    # Triangular-base timber frame converging to a pointed top at z=1980
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_rail_{sx}", 48, 48, 1980), *OAK), x=sx * 236, z=0))
    for i in range(8):
        rz = 220 + i * 210
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_rung_{i}", 424, 36, 36), *OAK), z=rz))
    # Burlap harvest garland draped across rungs
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("harvest_garland", 120), *BURLAP), x=0, y=-40, z=1120))
    return s3d.assembly("sd_orchard_ladder_single_tapered_fruit", *parts)
