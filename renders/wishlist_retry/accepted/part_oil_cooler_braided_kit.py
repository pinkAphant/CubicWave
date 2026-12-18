"""Finned engine oil cooler with anodized fittings and braided hoses."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#c4ccd2")
BLUE = ("painted_metal", "#285896")
HOSE = ("rubber", "#24282c")
BRASS = ("brass", "#c49a42")

def build():
    parts = []
    # Stacked aluminium cooling plates (240 x 120 x 200)
    parts.append(s3d.at(s3d.material(s3d.box("cooling_plate_0", 240, 120, 22), *ALUMINIUM), z=0))
    for i in range(1, 9):
        parts.append(s3d.at(s3d.material(s3d.box(f"cooling_plate_{i}", 232, 112, 10), *ALUMINIUM), z=12 + i * 22))
    parts.append(s3d.at(s3d.material(s3d.box("cooling_plate_top", 240, 120, 22), *ALUMINIUM), z=218))
    # Side end tanks connecting plates
    for sx in (-128, 128):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_tank_{sx}", 24, 120, 240), *ALUMINIUM), x=sx, z=0))
    # Anodized blue AN fittings on top
    with s3d.facets(10):
        for fx in (-65, 65):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"an_fitting_{fx}", 28, 48), *BLUE), x=fx, z=240))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"an_collar_{fx}", 36, 14), *BRASS), x=fx, z=262))
            # Braided hose loops extending to x=+-190 (total width 380)
            parts.append(s3d.at(s3d.material(s3d.torus(f"braided_hose_{fx}", 44, 14), *HOSE), x=fx + (28 if fx > 0 else -28), z=218, ry=90))
    asm = s3d.assembly("part_oil_cooler_braided_kit", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
