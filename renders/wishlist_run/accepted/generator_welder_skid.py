"""Engine-driven diesel welder-generator skid unit."""
import sand3d as s3d

STEEL = ("steel", "#383C40")
BLUE = ("painted_metal", "#2E5A88")
BRUSHED = ("brushed_steel", "#969CA2")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Forklift channel base (780 x 1280 x 120 at z=0)
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_rail_{sx}", 100, 1280, 120), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_cross_1", 580, 120, 100), *STEEL), y=-480, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("skid_cross_2", 580, 120, 100), *STEEL), y=480, z=20))

    # Exposed V-twin diesel engine block
    parts.append(s3d.at(s3d.material(s3d.box("engine_crankcase", 340, 560, 260), *BLUE), x=-120, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("engine_cyl_1", 140, 180, 220), *BLUE), x=-120, y=-140, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("engine_cyl_2", 140, 180, 220), *BLUE), x=-120, y=140, z=380))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_muffler", 160, 380), *STEEL), x=-120, y=340, z=480, rx=90))

    # Coupling shaft
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coupling_shaft", 90, 180), *BRUSHED), x=60, z=280, ry=90))

    # Finned brushed_steel alternator drum
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("alternator_drum", 420, 460), *BRUSHED), x=140, y=-230, z=340, rx=90))
        for fy in (-160, -40, 80, 200):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"alt_fin_{fy}", 460, 24), *BRUSHED), x=140, y=fy, z=340, rx=90))

    # Welder control panel & copper output terminals
    parts.append(s3d.at(s3d.material(s3d.box("welder_panel", 220, 120, 320), *STEEL), x=220, y=-340, z=420))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_term_pos", 44, 80), *COPPER), x=220, y=-400, z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_term_neg", 44, 80), *COPPER), x=220, y=-400, z=640))

    return s3d.assembly("generator_welder_skid", *parts)
