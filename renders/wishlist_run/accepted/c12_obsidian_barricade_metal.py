"""Volcanic obsidian and molten orange spiked metal defensive barricade."""
import sand3d as s3d

OBSIDIAN = ("painted_metal", "#16161A")
MOLTEN = ("light", "#FF5A1F")
STEEL = ("steel", "#2A2D34")


def build():
    parts = []
    # Twin A-frame obsidian skids seated at z=0
    for sx in (-1, 1):
        skid = s3d.at(
            s3d.material(s3d.box(f"obsidian_skid_{sx}", 90, 1150, 70), *OBSIDIAN),
            x=sx * 280,
            z=0,
        )
        strut_f = s3d.at(
            s3d.material(s3d.box(f"front_strut_{sx}", 70, 70, 1120), *OBSIDIAN),
            x=sx * 280,
            y=-320,
            z=60,
            rx=-14,
        )
        strut_b = s3d.at(
            s3d.material(s3d.box(f"rear_strut_{sx}", 70, 70, 1120), *OBSIDIAN),
            x=sx * 280,
            y=320,
            z=60,
            rx=14,
        )
        parts.extend([skid, strut_f, strut_b])

    # Central molten orange spiked metal shield plate
    shield = s3d.at(
        s3d.material(s3d.box("molten_shield_plate", 650, 44, 920), *MOLTEN),
        y=-40,
        z=120,
    )
    shield_back = s3d.at(
        s3d.material(s3d.box("steel_back_plate", 620, 30, 880), *STEEL),
        y=40,
        z=140,
    )
    parts.extend([shield, shield_back])

    # Razor crossbars and top spikes
    crossbar = s3d.at(
        s3d.material(s3d.box("razor_crossbar", 650, 60, 60), *STEEL),
        y=-60,
        z=680,
    )
    parts.append(crossbar)

    with s3d.facets(8):
        for sx in (-220, 0, 220):
            spike = s3d.at(
                s3d.material(s3d.cone(f"top_spike_{sx}", 60, 220, d2=10), *STEEL),
                x=sx,
                y=-40,
                z=1040,
            )
            parts.append(spike)

    return s3d.assembly("c12_obsidian_barricade_metal", *parts)
