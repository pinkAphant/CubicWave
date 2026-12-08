"""Wasteland wood-gasifier biomass reactor skid with twin cyclone pipes."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
DRUM = ("painted_metal", "#6D4128")
PIPE = ("brushed_steel", "#8C9298")
FIRE = ("light", "#FF6B1A")

W, D, H = 920, 1180, 1680


def build():
    parts = []
    # Skid base frame at z=0..120
    for sx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_rail_{sx}", 80, D, 120), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_deck", W - 160, D - 160, 40), *STEEL), z=120))

    # Tall fire-drum hearth hopper (d=560, h=1120) on left
    with s3d.facets(18):
        hearth = s3d.at(s3d.material(s3d.cylinder("hearth_drum", 560, 1120), *DRUM), x=-180, y=120, z=160)
        hopper = s3d.at(s3d.material(s3d.cone("hopper_cone", 560, 400, d2=180), *STEEL), x=-180, y=120, z=1280)
        parts.extend([hearth, hopper])

    # Glowing ember grate at hearth base
    parts.append(s3d.at(s3d.material(s3d.box("ember_grate", 260, 80, 140), *FIRE), x=-180, y=-160, z=240))

    # Twin brushed-steel cyclone-and-cooler pipes on right
    with s3d.facets(12):
        for i, cy in enumerate((-220, 220)):
            cyclone = s3d.at(s3d.material(s3d.cylinder(f"cyclone_pipe_{i}", 220, 1320), *PIPE), x=260, y=cy, z=160)
            cap = s3d.at(s3d.material(s3d.cone(f"cyclone_cap_{i}", 220, 200, d2=60), *PIPE), x=260, y=cy, z=1480)
            parts.extend([cyclone, cap])

    # Overhead exhaust manifold connecting hopper to cyclones at z=1680
    parts.append(s3d.at(s3d.material(s3d.box("exhaust_manifold", 620, 120, 80), *PIPE), x=40, y=0, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("manifold_drop", 120, 120, 120), *PIPE), x=-180, y=0, z=1560))

    return s3d.assembly("generator_wood_gasifier_rig", *parts)
