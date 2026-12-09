"""Volcanic obsidian electric arc furnace with copper coils and control box."""
import sand3d as s3d

OBSIDIAN = ("rock", "#16161A")
MOLTEN = ("light", "#FF5A1F")
COPPER = ("copper", "#C87338")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Octagonal obsidian furnace base seated at z=0
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("obsidian_furnace_base", 750, 420), *OBSIDIAN), z=0)
        parts.append(base)

        # Molten orange glowing core chamber
        core = s3d.at(s3d.material(s3d.cylinder("molten_core_chamber", 420, 360), *MOLTEN), z=420)
        parts.append(core)

        # 4 copper induction coils around core
        for i in range(4):
            coil = s3d.at(
                s3d.material(s3d.cylinder(f"copper_coil_{i}", 480, 48), *COPPER),
                z=460 + i * 84,
            )
            parts.append(coil)

        # Top obsidian exhaust hood & chimney
        hood = s3d.at(s3d.material(s3d.cone("obsidian_exhaust_hood", 680, 260, d2=260), *OBSIDIAN), z=780)
        chimney = s3d.at(s3d.material(s3d.cylinder("exhaust_chimney", 220, 260), *STEEL), z=1040)
        parts.extend([hood, chimney])

    # Side control box connected to base
    ctrl_box = s3d.at(s3d.material(s3d.box("furnace_control_box", 180, 260, 320), *STEEL), x=340, z=120)
    parts.append(ctrl_box)

    return s3d.assembly("c12_obsidian_electric_furnace", *parts)
