"""Mariachi guitar & velvet sombrero stand seated at z=0 (620x480x1180 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
OAK = ("oak", "#B86E32")
VELVET = ("velvet", "#1E2024")
SILVER = ("brushed_steel", "#C4CCD2")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-220, -160), (220, -160), (0, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_leg_%d" % i, 34, 420), *WALNUT), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_column", 44, 1020), *WALNUT), z=400))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_cradle", 260, 120, 40), *WALNUT), y=-40, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_body", 340, 90, 420), *OAK), y=-60, z=460))
        parts.append(s3d.at(s3d.material(s3d.box("guitar_neck", 60, 40, 420), *WALNUT), y=-60, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sombrero_brim", 620, 24), *VELVET), y=40, z=1120))
        parts.append(s3d.at(s3d.material(s3d.cone("sombrero_crown", 260, 90, d2=120), *VELVET), y=40, z=1090))
        parts.append(s3d.at(s3d.material(s3d.torus("sombrero_trim", 600, 16), *SILVER), y=40, z=1130))
    return s3d.assembly("wf_ddlm_sombrero_guitar_stand", *parts)
