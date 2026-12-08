"""Two-tier walnut wall record ledge displaying two upright retro LP jackets."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
FABRIC_A = ("fabric", "#FFAA2B")
FABRIC_B = ("fabric", "#E85A4F")


def build():
    parts = []
    # Two-tier walnut wall record ledge seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("ledge_lower", 640, 120, 24), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ledge_upper", 640, 120, 24), *WALNUT), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("ledge_back", 640, 24, 204), *WALNUT), y=48, z=24))

    # Two upright retro LP jackets
    parts.append(s3d.at(s3d.material(s3d.box("lp_jacket_1", 300, 12, 300), *FABRIC_A), x=-150, y=20, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("lp_jacket_2", 300, 12, 300), *FABRIC_B), x=150, y=20, z=24))

    return s3d.assembly("vinyl_display_shelf_wall", *parts)
