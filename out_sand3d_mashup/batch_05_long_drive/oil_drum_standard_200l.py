"""Standard 55-gallon (200L) rusted red ribbed steel oil drum with dual top bungs (585x585x885 mm)."""
import sand3d as s3d

DRUM_RED = ("painted_metal", "#963024")
RUST = ("steel", "#6E4026")
STEEL = ("steel", "#5A5E64")


def build():
    parts = []
    with s3d.facets(24):
        parts.append(s3d.material(s3d.cylinder("drum_body", 572, 875), *DRUM_RED))
        # Rolled chimes + 2 rolling hoops
        for hz in (0, 290, 585, 862):
            parts.append(s3d.at(s3d.material(s3d.torus(f"hoop_{hz}", 576, 22), *RUST), z=hz))
        # 2-inch & 3/4-inch top bung caps
        parts.append(s3d.at(s3d.material(s3d.cylinder("bung_lg", 62, 18), *STEEL), x=-165, z=868))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bung_sm", 32, 18), *STEEL), x=165, z=868))
    asm = s3d.assembly("oil_drum_standard_200l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
