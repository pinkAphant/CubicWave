"""Weathered yellow-and-black hazard-striped 200L roadside chemical drum (585x585x885 mm)."""
import sand3d as s3d

HAZ_YEL = ("painted_metal", "#D4A624")
HAZ_BLK = ("painted_metal", "#222428")
STEEL = ("steel", "#686D72")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.material(s3d.cylinder("drum_bot", 572, 295), *HAZ_BLK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_mid", 574, 290), *HAZ_YEL), z=295))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_top", 572, 290), *HAZ_BLK), z=585))
        for hz in (0, 295, 585, 862):
            parts.append(s3d.at(s3d.material(s3d.torus(f"hoop_{hz}", 578, 22), *STEEL), z=hz))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bung", 62, 20), *HAZ_YEL), x=-150, z=868))
    asm = s3d.assembly("oil_drum_hazard_striped", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
