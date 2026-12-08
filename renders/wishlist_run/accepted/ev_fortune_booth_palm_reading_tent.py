"""Stylized low-poly fortune booth (palm reading tent) seated at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#522268")
BRASS = ("brass", "#D4A83A")
WOOD = ("walnut", "#5E3A20")
VELVET = ("velvet", "#7A2458")


def build():
    parts = []
    with s3d.facets(12):
        # Hexagonal base deck seated at z=0
        deck = s3d.at(s3d.material(s3d.cylinder("booth_hex_deck", 1800, 80), *WOOD), z=0)
        parts.append(deck)

        # 6 pointed hexagonal tent panels (z=80..2200)
        for i in range(6):
            panel = s3d.at(
                s3d.material(s3d.wedge(f"tent_panel_{i}", 620, 620, 2120, top=0), *FABRIC),
                x=0,
                y=0,
                z=80,
                rz=i * 60,
            )
            parts.append(panel)

        # Brass star finial at z=2200..2600
        finial_base = s3d.at(s3d.material(s3d.cylinder("finial_base", 120, 120), *BRASS), z=2200)
        finial_star = s3d.at(s3d.material(s3d.cone("finial_star", 220, 280, d2=20), *BRASS), z=2320)
        parts.extend([finial_base, finial_star])

        # Open front tie-backs (2 brass posts flanking front opening)
        for sx in (-320, 320):
            tie_post = s3d.at(s3d.material(s3d.cylinder(f"tie_post_{sx}", 48, 1400), *BRASS), x=sx, y=-680, z=80)
            parts.append(tie_post)

        # Low reading table + velvet stool seated on deck (z=80)
        table_top = s3d.at(s3d.material(s3d.box("reading_table_top", 680, 480, 40), *WOOD), x=0, y=-180, z=680)
        table_leg_l = s3d.at(s3d.material(s3d.box("table_leg_l", 50, 50, 600), *WOOD), x=-280, y=-180, z=80)
        table_leg_r = s3d.at(s3d.material(s3d.box("table_leg_r", 50, 50, 600), *WOOD), x=280, y=-180, z=80)
        stool = s3d.at(s3d.material(s3d.cylinder("velvet_stool", 340, 420), *VELVET), x=0, y=240, z=80)
        parts.extend([table_top, table_leg_l, table_leg_r, stool])

    return s3d.assembly("ev_fortune_booth_palm_reading_tent", *parts)
