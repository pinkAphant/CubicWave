"""Automotive engine coolant radiator with finned aluminium core, end tanks, and brass cap."""
import sand3d as s3d

ALU = ("aluminium", "#B6BEC6")
PLASTIC = ("plastic", "#22252A")
RUBBER = ("rubber", "#1B1E22")
BRASS = ("brass", "#D4A446")


def build():
    core = s3d.at(s3d.material(s3d.box("aluminium_core_slab", 580, 74, 412), *ALU), z=16)
    parts = [core]

    for i, rz in enumerate((40, 108, 176, 244, 312, 380)):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"cooling_rib_{i}", 572, 86, 12), *ALU), z=rz)
        )

    tank_l = s3d.at(s3d.material(s3d.box("left_header_tank", 70, 96, 440), *PLASTIC), x=-325, z=0)
    tank_r = s3d.at(s3d.material(s3d.box("right_header_tank", 70, 96, 440), *PLASTIC), x=325, z=0)
    parts.extend([tank_l, tank_r])

    for side, fx in [("flange_l", -348), ("flange_r", 348)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"{side}_bot", 24, 104, 14), *PLASTIC), x=fx, z=4))
        parts.append(s3d.at(s3d.material(s3d.box(f"{side}_top", 24, 104, 14), *PLASTIC), x=fx, z=422))

    # For rx=90, y= sets +Y end (spans y-h..y); y=-27 -> -55..-27, y=+55 -> +27..+55
    with s3d.facets(10):
        inlet_neck = s3d.at(
            s3d.material(s3d.tube("inlet_hose_neck", 42, 26, 28), *RUBBER),
            x=-325, y=-27, z=360, rx=90,
        )
        outlet_neck = s3d.at(
            s3d.material(s3d.tube("outlet_hose_neck", 42, 26, 28), *RUBBER),
            x=325, y=55, z=70, rx=90,
        )
        filler_neck = s3d.at(
            s3d.material(s3d.cylinder("brass_filler_cap", 54, 16), *BRASS),
            x=325, z=440,
        )
        parts.extend([inlet_neck, outlet_neck, filler_neck])

    cap_wing = s3d.at(
        s3d.material(s3d.box("filler_cap_wings", 66, 16, 10), *BRASS),
        x=325, z=450,
    )
    parts.append(cap_wing)

    return s3d.assembly("garage_spare_radiator", *parts)
