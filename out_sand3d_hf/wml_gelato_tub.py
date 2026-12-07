"""Italian gelateria counter display tub with marble plinth, brushed-steel chilled well, glass sneeze guard, and watermelon sorbet mounds."""
import sand3d as s3d

MARBLE = ("marble", "#EEF5DF")
STEEL = ("brushed_steel", "#B5BDC4")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#C8E6F0")
FLESH_RED = ("foam", "#E83B4E")
RIND_DARK = ("painted_metal", "#1F5E2E")
SEED = ("ceramic", "#231B18")


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("gelato_marble_base", 640, 440, 180), *MARBLE), z=0)
    band = s3d.at(s3d.material(s3d.box("rind_trim_band", 656, 456, 30), *RIND_DARK), z=142)
    parts.extend([base, band])

    well_outer = s3d.at(s3d.material(s3d.box("chilled_steel_well", 620, 420, 140), *STEEL), z=180)
    well_cut = s3d.at(s3d.box("well_cavity", 560, 360, 110), z=210)
    well = s3d.cut(well_outer, well_cut)
    parts.append(well)

    with s3d.facets(10):
        for i, (mx, my) in enumerate([(-160, -80), (0, -80), (160, -80), (-160, 80), (0, 80), (160, 80)]):
            mound = s3d.at(s3d.material(s3d.dome(f"sorbet_mound_{i}", 136, 76), *FLESH_RED), x=mx, y=my, z=210)
            parts.append(mound)
            parts.append(s3d.at(s3d.material(s3d.box(f"sorbet_seed_{i}", 14, 18, 12), *SEED), x=mx + 18, y=my - 12, z=280))

    for i, px in enumerate([-270, 270]):
        parts.append(s3d.at(s3d.material(s3d.box(f"guard_post_{i}", 24, 24, 190), *BRASS), x=px, y=-170, z=320))

    sneeze_glass = s3d.at(s3d.material(s3d.box("sneeze_guard_glass", 590, 12, 160), *GLASS), x=0, y=-140, z=430, rx=30)
    top_glass = s3d.at(s3d.material(s3d.box("top_shelf_glass", 578, 200, 12), *GLASS), x=0, y=-70, z=504)
    parts.extend([sneeze_glass, top_glass])

    return s3d.assembly("wml_gelato_tub", *parts)
