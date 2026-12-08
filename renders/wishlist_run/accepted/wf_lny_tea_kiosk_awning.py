"""Street tea-house stall with oak counter, copper samovar urns, lattice sides, and scalloped awning."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
PINE = ("pine", "#C2965E")
COPPER = ("copper", "#B87333")
FABRIC = ("fabric", "#B82020")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # Oak counter with recessed front serving bay
    parts.append(s3d.at(s3d.material(s3d.box("counter_body", 1800, 1200, 880), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1840, 1240, 40), *OAK), z=880))

    # Copper samovar urns on counter
    with s3d.facets(8):
        for ux in (-520, -260):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"samovar_{ux}", 180, 320), *COPPER), x=ux, y=120, z=920))
            parts.append(s3d.at(s3d.material(s3d.dome(f"samovar_dome_{ux}", 180, 110), *COPPER), x=ux, y=120, z=1240))

    # Slatted pine lattice side screens
    for sx in (-860, 860):
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_post_f_{sx}", 60, 60, 2000), *PINE), x=sx, y=-560, z=400))
        parts.append(s3d.at(s3d.material(s3d.box(f"lattice_post_b_{sx}", 60, 60, 2000), *PINE), x=sx, y=560, z=400))
        for rz in range(1000, 1900, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"lattice_slat_{sx}_{rz}", 40, 1120, 40), *PINE), x=sx, y=0, z=rz))

    # Scalloped red fabric awning
    parts.append(s3d.at(s3d.material(s3d.box("awning_canopy", 1800, 1200, 60), *FABRIC), z=2140, rx=8))
    with s3d.facets(6):
        for ax in range(-750, 751, 250):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"awning_scallop_{ax}", 160, 40), *FABRIC), x=ax, y=-600, z=2080, rx=90))

    return s3d.assembly("wf_lny_tea_kiosk_awning", *parts)
