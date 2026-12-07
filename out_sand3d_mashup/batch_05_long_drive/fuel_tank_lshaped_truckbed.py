"""Diamond-plate aluminum L-shaped pickup bed fuel transfer tank with upper toolbox lid (1480x720x620 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#B2B8BE")
DARK = ("steel", "#34383C")


def build():
    parts = []
    # Full-depth lower tank base
    parts.append(s3d.material(s3d.box("lower_tank", 1480, 720, 290), *ALU))
    # Tall rear fuel riser leg of the L-profile
    parts.append(s3d.at(s3d.material(s3d.box("rear_riser", 1480, 340, 330), *ALU), y=190, z=290))
    # Integrated front lockable toolbox compartment
    parts.append(s3d.at(s3d.material(s3d.box("toolbox_lid", 1460, 360, 120), *ALU), y=-170, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("latch", 120, 22, 42), *DARK), y=-356, z=335))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fill_cap", 84, 48), *DARK), x=-520, y=190, z=615))
    asm = s3d.assembly("fuel_tank_lshaped_truckbed", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
