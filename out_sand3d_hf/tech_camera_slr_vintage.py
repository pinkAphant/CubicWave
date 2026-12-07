"""Vintage 35mm SLR film camera resting upright at z=0 with stepped lens barrel."""
import sand3d as s3d

STEEL = ("brushed_steel", "#CFD4DA")
LEATHER = ("leather", "#24262A")
RUBBER = ("rubber", "#1C1E22")
LENS_GLASS = ("glass", "#1B2634")


def build():
    parts = []
    # Brushed steel bottom plate, black leather body grip, brushed steel top plate
    parts.append(s3d.at(s3d.material(s3d.box("bottom_plate", 146, 46, 12), *STEEL), y=33, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("body_grip", 146, 42, 52), *LEATHER), y=33, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("top_plate", 146, 46, 14), *STEEL), y=33, z=64))

    # Angular center pentaprism hump + hot-shoe rail (z = 76..96)
    parts.append(s3d.at(s3d.material(s3d.wedge("pentaprism_hump", 52, 44, 16, top=22), *STEEL), y=33, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("hot_shoe", 24, 22, 10), *RUBBER), y=35, z=86))

    # Top shutter & rewind chrome dials
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rewind_dial", 22, 12), *STEEL), x=-48, y=33, z=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shutter_dial", 20, 12), *STEEL), x=48, y=33, z=74))

        # Stepped cylindrical black rubber + glass lens barrel (y = 14..-56 -> total Y = 112 mm)
        barrel_1 = s3d.material(s3d.cylinder("lens_barrel_base", 64, 38), *RUBBER)
        barrel_2 = s3d.material(s3d.cylinder("lens_barrel_front", 54, 28), *RUBBER)
        glass = s3d.material(s3d.cylinder("lens_glass", 42, 10), *LENS_GLASS)
        parts.append(s3d.at(barrel_1, y=14, z=38, rx=90))
        parts.append(s3d.at(barrel_2, y=-22, z=38, rx=90))
        parts.append(s3d.at(glass, y=-46, z=38, rx=90))

    return s3d.assembly("tech_camera_slr_vintage", *parts)
