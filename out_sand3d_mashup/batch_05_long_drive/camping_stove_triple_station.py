"""Three-burner roadside camp chef station with fold-out side shelves and windscreen (1320x440x860 mm)."""
import sand3d as s3d

BLACK = ("painted_metal", "#282B30")
GALV = ("brushed_steel", "#969CA2")
RED = ("plastic", "#C42E26")


def build():
    parts = []
    for sx in (-420, 420):
        for sy in (-185, 185):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 34, 34, 710), *BLACK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stove_box", 890, 410, 95), *BLACK), z=705))
    parts.append(s3d.at(s3d.material(s3d.box("windscreen", 890, 18, 155), *BLACK), y=196, z=795))
    # Fold-out galvanized side prep shelves
    for sx in (-655, 655):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{sx}", 410, 380, 22), *GALV), x=sx, z=760))
    with s3d.facets(14):
        for bx in (-280, 0, 280):
            parts.append(s3d.at(s3d.material(s3d.torus(f"burner_{bx}", 165, 18), *BLACK), x=bx, z=800))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{bx}", 28, 26), *RED), x=bx, y=-215, z=750, rx=90))
    asm = s3d.assembly("camping_stove_triple_station", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
