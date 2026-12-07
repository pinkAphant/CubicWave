"""Cylindrical aluminum semi-truck side-step saddle fuel tank with mounting bands (1650x680x660 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#B0B6BC")
STRAP = ("steel", "#3A3E42")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cyl_tank", 620, 1620), *ALU), x=-810, z=310, ry=90))
        for sx in (-540, 0, 540):
            parts.append(s3d.at(s3d.material(s3d.torus(f"band_{sx}", 634, 22), *STRAP), x=sx, z=310, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fill_cap", 98, 42), *BRASS), x=480, z=618))
    # Integrated perforated side-step grating along front
    parts.append(s3d.at(s3d.material(s3d.box("step_tread", 1360, 140, 24), *STRAP), y=-315, z=210))
    asm = s3d.assembly("fuel_tank_semitruck_saddle", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
