"""Stylized low-poly truss rig (crank tbar stand) with 4 PAR cans."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
DARK = ("steel", "#1E2024")
LIGHT = ("light", "#FF6820")


def build():
    parts = []
    with s3d.facets(8):
        for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"par_can_{i}", 220, 260), *DARK), x=sx * 420, y=sy * 220, z=2590))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"par_lens_{i}", 200, 20), *LIGHT), x=sx * 420, y=sy * 220, z=2570))
    parts.append(s3d.at(s3d.material(s3d.box("tbar_cross", 1450, 60, 60), *STEEL), z=2790))
    parts.append(s3d.at(s3d.material(s3d.box("tbar_stem", 60, 60, 220), *STEEL), z=2570))
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 600, 600, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_mast", 80, 80, 2510), *STEEL), z=60))
    return s3d.assembly("ev_truss_rig_crank_tbar_stand", *parts)
