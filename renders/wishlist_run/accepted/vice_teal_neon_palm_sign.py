"""Vice City C12 vice_teal neon palm sign seated at z=0: electric teal (#00a896) and chrome (#d0d6dc) freestanding roadside neon palm-tree sign on pedestal base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
NEON = ("light", "#00E5FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 400, 120), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_pole", 90, 1980), *CHROME), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_orb", 220), *NEON), z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("teal_sign_board", 320, 60, 620), *TEAL), y=-40, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar", 260, 24, 60), *NEON), y=-76, z=1380))
    return s3d.assembly("vice_teal_neon_palm_sign", *parts)
