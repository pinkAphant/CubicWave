"""Scorched open-top 55-gallon steel burn barrel with perforated lower air-intake holes (585x585x875 mm)."""
import sand3d as s3d

SCORCH = ("steel", "#3B3430")
RUST = ("steel", "#6E3F24")


def build():
    parts = []
    with s3d.facets(22):
        shell = s3d.material(s3d.tube("barrel_wall", 572, 540, 875), *SCORCH)
        holes = []
        for ang in range(0, 360, 45):
            holes.append(s3d.at(s3d.cylinder(f"vent_{ang}", 58, 120), x=275, z=120, ry=90, rz=ang))
        parts.append(s3d.cut(shell, *holes))
        parts.append(s3d.material(s3d.cylinder("bottom_floor", 550, 24), *RUST))
        for hz in (290, 585):
            parts.append(s3d.at(s3d.material(s3d.torus(f"rib_{hz}", 576, 20), *RUST), z=hz))
    asm = s3d.assembly("oil_drum_burn_barrel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
