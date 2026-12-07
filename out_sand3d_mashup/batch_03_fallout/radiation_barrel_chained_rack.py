"""Steel-rack chained pair of rusted wasteland hazard barrels (1320x720x1020mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#744430")
BAND = ("painted_metal", "#323436")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#66FF3A")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_l", 560, 900), *DRUM), x=-340, z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_r", 560, 900), *DRUM), x=340, z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("manifold_pipe", 64, 680), *STEEL), x=-340, z=1020, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valve_l", 64, 120), *BAND), x=-340, z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valve_r", 64, 120), *BAND), x=340, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("skid_tray", 1320, 680, 60), *STEEL), z=0))
    return s3d.assembly("radiation_barrel_chained_rack", *parts)
