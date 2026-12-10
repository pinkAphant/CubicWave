"""Industrial gray and safety yellow commercial kitchen rooftop exhaust fan mushroom hood with elbow duct."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
DARK = ("steel", "#2A2E34")


def build():
    parts = []
    # Base curb flange seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("curb_flange", 1100, 1300, 60), *GRAY), z=0))
    # Vertical duct riser
    parts.append(s3d.at(s3d.material(s3d.box("duct_riser", 620, 620, 920), *GRAY), x=-180, z=60))
    # Safety-yellow elbow transition box
    parts.append(s3d.at(s3d.material(s3d.box("elbow_box", 720, 720, 320), *YELLOW), x=-180, z=980))
    # Horizontal exhaust duct
    parts.append(s3d.at(s3d.material(s3d.box("exhaust_duct", 760, 1100, 320), *GRAY), x=-180, y=100, z=980))
    # Mushroom exhaust hood cap
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("mushroom_hood", 1060, 260, d2=320), *YELLOW), x=-180, z=1140))
    return s3d.assembly("roof_haz_exhaust_hood_duct", *parts)
