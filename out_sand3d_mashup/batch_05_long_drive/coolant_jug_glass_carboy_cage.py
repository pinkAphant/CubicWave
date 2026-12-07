"""Salvaged 15L green-glass desert water carboy wrapped in a rusted wire basket (295x295x430 mm)."""
import sand3d as s3d

GREEN_GLASS = ("glass", "#5C9A76")
WIRE_RUST = ("steel", "#6E462E")
CORK = ("oak", "#9A744C")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_body", 265, 250), *GREEN_GLASS), z=12))
        parts.append(s3d.at(s3d.material(s3d.cone("glass_shoulder", 265, 95, d2=72), *GREEN_GLASS), z=262))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_neck", 68, 55), *GREEN_GLASS), z=355))
        parts.append(s3d.at(s3d.material(s3d.cone("cork_plug", 56, 32, d2=64), *CORK), z=398))
        # Wire basket rings
        for rz in (12, 125, 240):
            parts.append(s3d.at(s3d.material(s3d.torus(f"wire_ring_{rz}", 280, 12), *WIRE_RUST), z=rz))
        for ang in range(0, 360, 45):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wire_v_{ang}", 10, 248), *WIRE_RUST), x=142, z=6, rz=ang))
        parts.append(s3d.material(s3d.cylinder("cage_base", 280, 12), *WIRE_RUST))
    asm = s3d.assembly("coolant_jug_glass_carboy_cage", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
