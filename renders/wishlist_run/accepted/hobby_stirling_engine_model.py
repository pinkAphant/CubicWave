"""Desktop brass and glass Stirling hot-air engine model (190x110x130 mm)."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
GLASS = ("glass", "#E6F4FA")
BRASS = ("brass", "#E0B43E")
BURNER_GLASS = ("glass", "#DCEEF4")


def build():
    parts = []
    # Oak plinth (190 x 110 x 18)
    plinth = s3d.at(s3d.material(s3d.box("oak_plinth", 190, 110, 18), *OAK), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # Glass power cylinder (d=48, h=76)
        cyl = s3d.at(s3d.material(s3d.cylinder("glass_power_cylinder", 48, 76), *GLASS), x=-45, z=18)
        # Brass end caps
        cap_b = s3d.at(s3d.material(s3d.cylinder("cylinder_cap_bottom", 54, 10), *BRASS), x=-45, z=18)
        cap_t = s3d.at(s3d.material(s3d.cylinder("cylinder_cap_top", 54, 10), *BRASS), x=-45, z=94)
        # Spoked brass flywheel (d=92, h=14)
        fly = s3d.at(s3d.material(s3d.cylinder("brass_flywheel", 92, 14), *BRASS), x=42, z=64, rx=90)
        # Connecting rod
        rod = s3d.at(s3d.material(s3d.box("connecting_rod", 12, 12, 56), *BRASS), x=-10, z=40, ry=25)
        # Glass spirit burner
        burner = s3d.at(s3d.material(s3d.cylinder("spirit_burner", 34, 38), *BURNER_GLASS), x=42, z=18)

    parts.extend([cyl, cap_b, cap_t, fly, rod, burner])
    return s3d.assembly("hobby_stirling_engine_model", *parts)
