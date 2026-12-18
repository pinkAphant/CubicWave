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
    parts.append(s3d.at(s3d.material(s3d.box("duct_riser", 620, 620, 1040), *GRAY), x=180, z=60))
    # Safety-yellow exhaust hood canopy + mushroom cap
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("hood_canopy", 1100, 260, d2=340), *YELLOW), x=-80, z=1100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mushroom_cap", 960, 40), *YELLOW), x=-80, z=1360))
    return s3d.assembly("roof_haz_exhaust_hood_duct", *parts)
