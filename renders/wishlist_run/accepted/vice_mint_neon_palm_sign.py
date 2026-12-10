"""Vice City C12 miami_mint neon palm sign seated at z=0: seafoam mint (#7ed9c4) and coral (#f26d5b) freestanding roadside neon palm-tree sign on pedestal base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MINT = ("painted_metal", "#7ED9C4")
CORAL = ("painted_metal", "#F26D5B")
NEON = ("light", "#FFE45E")
CONCRETE = ("concrete", "#D8D2C4")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base", 400, 120), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_pole", 90, 1980), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("palm_trunk", 110, 1100), *CORAL), x=0, z=950))
        for i, ang in enumerate((0, 45, 90, 135, 180, 225)):
            parts.append(s3d.at(s3d.material(s3d.box(f"frond_{i}", 360, 40, 40), *MINT), x=0, z=2020, rz=ang))
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_sun", 220), *NEON), x=0, z=1880))
    return s3d.assembly("vice_mint_neon_palm_sign", *parts)
