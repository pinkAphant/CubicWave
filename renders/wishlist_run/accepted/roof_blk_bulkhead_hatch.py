"""Rooftop industrial matte_black bulkhead hatch seated at z=0: matte black (#22252a) and brushed aluminum (#c4cbd1) sloped rooftop stair bulkhead housing with real steel access door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")
STEEL = ("steel", "#3A4048")


def build():
    parts = []
    # Hollow sloped rooftop bulkhead housing (1300 x 1450 x 1600)
    outer = s3d.at(s3d.material(s3d.box("bulkhead_outer", 1300, 1450, 1600), *BLACK), z=0)
    inner = s3d.at(s3d.box("bulkhead_void", 1140, 1290, 1440), z=0)
    parts.append(s3d.cut(outer, inner))

    # Brushed aluminum sloped roof cap + side trim rails
    parts.append(s3d.at(s3d.material(s3d.box("alu_cap", 1340, 1490, 40), *ALU), z=1560))
    for sx in (-630, 630):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 40, 1450, 60), *ALU), x=sx, z=1500))

    # Real steel access door with handle + kickplate
    door = s3d.at(s3d.material(s3d.box("steel_door", 860, 40, 1420), *STEEL), y=-705, z=0)
    kick = s3d.at(s3d.material(s3d.box("kickplate", 860, 16, 260), *ALU), y=-730, z=0)
    handle = s3d.at(s3d.material(s3d.box("door_handle", 30, 60, 140), *ALU), x=340, y=-740, z=960)
    parts.extend([door, kick, handle])

    return s3d.assembly("roof_blk_bulkhead_hatch", *parts)
