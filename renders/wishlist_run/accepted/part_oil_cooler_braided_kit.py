"""Finned engine oil cooler with AN fittings seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
BLUE = ("painted_metal", "#285896")
BRAID = ("steel", "#7A828A")


def build():
    parts = []
    with s3d.facets(10):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"cooling_plate_{i}", 320, 104, 12), *ALU), z=20 + i * 20))
        parts.append(s3d.at(s3d.material(s3d.box("end_plate_l", 24, 120, 140), *ALU), x=-170, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("end_plate_r", 24, 120, 140), *ALU), x=170, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("an_fitting_l", 36, 60), *BLUE), x=-190, z=70, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("an_fitting_r", 36, 60), *BLUE), x=190, z=70, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("braided_hose_l", 60, 16), *BRAID), x=-190, z=70, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("braided_hose_r", 60, 16), *BRAID), x=190, z=70, ry=90))
    return s3d.assembly("part_oil_cooler_braided_kit", *parts)
