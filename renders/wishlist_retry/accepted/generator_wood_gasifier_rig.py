"""Wasteland wood-gasifier biomass reactor skid seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
DRUM = ("painted_metal", "#6D4128")
PIPE = ("brushed_steel", "#8C9298")
FILTER = ("painted_metal", "#4A5258")


def build():
    parts = []
    # Base skid frame (920 x 1180 x 120)
    skid = s3d.at(s3d.material(s3d.box("skid_base", 920, 1180, 120), *STEEL), z=0)
    parts.append(skid)

    # Tall fire-drum hearth hopper (d=560, h=1120)
    with s3d.facets(18):
        hearth = s3d.at(s3d.material(s3d.cylinder("hearth_drum", 560, 1120), *DRUM), x=-140, y=120, z=120)
        hopper = s3d.at(s3d.material(s3d.cone("hopper_funnel", 320, 440, d2=560), *DRUM), x=-140, y=120, z=1240)
        parts.extend([hearth, hopper])

        # Twin cyclone-and-cooler pipes + filter barrel
        for px in (240, 380):
            pipe = s3d.at(s3d.material(s3d.cylinder(f"exhaust_pipe_{px}", 110, 1560), *PIPE), x=px, y=240, z=120)
            parts.append(pipe)
        filter_barrel = s3d.at(s3d.material(s3d.cylinder("filter_barrel", 280, 680), *FILTER), x=280, y=-260, z=120)
        parts.append(filter_barrel)

    return s3d.assembly("generator_wood_gasifier_rig", *parts)
