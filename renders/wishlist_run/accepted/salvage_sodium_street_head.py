"""salvage_sodium_street_head — 380x760x240 mm salvaged cobra-head highway sodium-vapor streetlight fixture seated at z=0: cast aluminium hood with rear steel pipe-clamp neck and lower prismatic amber refractor lens."""
import sand3d as s3d

ALU = ("aluminium", "#9EA4AA")
STEEL = ("steel", "#52565C")
AMBER = ("glass", "#FFBB55")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pipe_clamp", 64, 120), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("riser_pipe", 48, 120), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("refractor_lens", 220, 48), *AMBER), z=192))
    parts.append(s3d.at(s3d.material(s3d.box("hood_shell", 380, 760, 100), *ALU), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("hood_crown", 260, 560, 40), *ALU), z=200))
    return s3d.assembly("salvage_sodium_street_head", *parts)
