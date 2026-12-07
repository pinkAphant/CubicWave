"""Weathered blue 200L fuel drum fitted with a cast-iron hand-crank rotary transfer pump (720x585x1480 mm)."""
import sand3d as s3d

DRUM_BLU = ("painted_metal", "#2D5270")
PUMP_RED = ("painted_metal", "#9E3428")
STEEL = ("steel", "#70757A")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.material(s3d.cylinder("drum", 572, 875), *DRUM_BLU))
        for hz in (0, 290, 585, 862):
            parts.append(s3d.at(s3d.material(s3d.torus(f"hoop_{hz}", 576, 20), *STEEL), z=hz))
        # Standpipe + rotary pump housing + discharge spout + crank handle
        parts.append(s3d.at(s3d.material(s3d.cylinder("standpipe", 38, 390), *STEEL), x=-140, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_body", 165, 95), *PUMP_RED), x=-140, y=48, z=1290, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_pipe", 28, 220), *STEEL), x=-140, z=1320, ry=72))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_knob", 28, 95), *STEEL), x=-25, y=-110, z=1370, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("crank_arm", 145, 20, 24), *STEEL), x=-80, y=-58, z=1320, ry=-32))
    asm = s3d.assembly("oil_drum_rotary_pump", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
