"""Heavy cast-iron twin-burner desert camp cooker on 4 tall removable steel legs (740x390x780 mm)."""
import sand3d as s3d

IRON = ("steel", "#2A2D30")
BRASS = ("brass", "#B8903C")


def build():
    parts = []
    for sx in (-330, 330):
        for sy in (-165, 165):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 34, 34, 710), *IRON), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame", 730, 385, 68), *IRON), z=705))
    with s3d.facets(18):
        for bx in (-185, 185):
            parts.append(s3d.at(s3d.material(s3d.torus(f"ring_{bx}", 220, 24), *IRON), x=bx, z=755))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{bx}", 28, 32), *BRASS), x=bx, y=-205, z=735, rx=90))
    asm = s3d.assembly("camping_stove_castiron_stand", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
