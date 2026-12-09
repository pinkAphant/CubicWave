"""Stylized low-poly rave portal arch with UV-reactive neon ribs."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#201830")
NEON_UV = ("light", "#9840FF")
NEON_CYAN = ("light", "#28E8FF")


def build():
    parts = []
    with s3d.facets(12):
        for side, sx in [("left", -1), ("right", 1)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"portal_foot_{side}", 420, 650, 120), *DARK_METAL), x=sx * 1090, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"portal_pillar_{side}", 220, 260, 1500), *DARK_METAL), x=sx * 1090, z=120))
            parts.append(s3d.at(s3d.material(s3d.box(f"portal_neon_pillar_{side}", 48, 280, 1420), *NEON_UV), x=sx * 970, z=160))
        parts.append(s3d.at(s3d.material(s3d.box("portal_lintel", 2600, 260, 220), *DARK_METAL), z=1620))
        parts.append(s3d.at(s3d.material(s3d.box("portal_neon_lintel", 2520, 280, 48), *NEON_UV), z=1600))
        parts.append(s3d.at(s3d.material(s3d.box("portal_crown", 1800, 220, 910), *DARK_METAL), z=1840))
        parts.append(s3d.at(s3d.material(s3d.box("portal_crown_neon", 1720, 240, 60), *NEON_CYAN), z=2690))
    return s3d.assembly("ev_rave_totem_uv_geometric_arch", *parts)
