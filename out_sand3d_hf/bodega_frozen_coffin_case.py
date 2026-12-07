"""Open-top island supermarket frozen-food coffin freezer seated at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#EDF0EB")
RUBBER = ("rubber", "#22252A")
GLASS = ("glass", "#DCF0F4")
STEEL = ("brushed_steel", "#C4CACF")
FOOD_COLORS = ["#E63946", "#3B82C4", "#F4B942", "#2A9D8F", "#9B5DE5", "#E88438"]


def build():
    # Crisp white outer cabinet hollowed from +Z into an open-top refrigerated well
    outer = s3d.at(
        s3d.material(s3d.box("freezer_cabinet", 2180, 1000, 780), *WHITE),
        z=0,
    )
    well_cut = s3d.at(
        s3d.box("freezer_well_cut", 2000, 820, 540),
        z=240,
    )
    cabinet = s3d.cut(outer, well_cut)

    # Recessed brushed_steel cold well liner floor
    liner = s3d.at(
        s3d.material(s3d.box("cold_well_liner", 1990, 810, 20), *STEEL),
        z=236,
    )

    parts = [cabinet, liner]

    # Dark rubber shopping-cart bumper rail wrapping all four sides (2200 x 1020 overall)
    parts.append(s3d.at(s3d.material(s3d.box("bumper_f", 2200, 24, 44), *RUBBER), y=-498, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("bumper_b", 2200, 24, 44), *RUBBER), y=498, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("bumper_l", 24, 972, 44), *RUBBER), x=-1088, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("bumper_r", 24, 972, 44), *RUBBER), x=1088, z=640))

    # Clear glass low perimeter sneeze-guard collars around rim (z=780..920)
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_glass_f", 2160, 12, 140), *GLASS), y=-480, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_glass_b", 2160, 12, 140), *GLASS), y=480, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_glass_l", 12, 948, 140), *GLASS), x=-1074, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_glass_r", 12, 948, 140), *GLASS), x=1074, z=780))

    # Bright frozen dinner cartons and ice-cream tubs packed in well
    for ix in range(5):
        for iy in range(2):
            fx = -760 + ix * 380
            fy = -190 + iy * 380
            hex_c = FOOD_COLORS[(ix + iy) % len(FOOD_COLORS)]
            carton = s3d.at(
                s3d.material(s3d.box(f"frozen_pack_{ix}_{iy}", 320, 320, 220), "plastic", hex_c),
                x=fx,
                y=fy,
                z=256,
            )
            parts.append(carton)

    return s3d.assembly("bodega_frozen_coffin_case", *parts)
