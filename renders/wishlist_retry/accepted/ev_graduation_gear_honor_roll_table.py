"""Stylized low-poly honor-roll graduation gear table with velvet skirt and brass cards."""
import sand3d as s3d

VELVET = ("velvet", "#1C3868")
BRASS = ("brass", "#D4A83A")
PAPER = ("plastic", "#F4F2EA")
LEATHER = ("leather", "#7A2828")

WIDTH = 1850
DEPTH = 780
HEIGHT = 780


def build():
    parts = []
    with s3d.facets(12):
        # Pleated 12-gon velvet table skirt seated at z=0
        skirt = s3d.at(
            s3d.material(s3d.cylinder("velvet_pleated_skirt", 740, 700), *VELVET),
            x=0,
            y=0,
            z=0,
        )
        skirt = s3d.at(skirt, ry=90, z=370)
        skirt = s3d.cut(skirt, s3d.at(s3d.box("skirt_trim", 1900, 800, 100), z=-100))
        parts.append(skirt)

        # Tabletop slab (z=700..740)
        top = s3d.at(
            s3d.material(s3d.box("tabletop_slab", WIDTH, DEPTH, 40), *VELVET),
            x=0,
            y=0,
            z=700,
        )
        parts.append(top)

        # Stacked diploma folders & brass name card holders reaching z=780
        for idx, dx in enumerate((-560, 0, 560)):
            folder = s3d.at(
                s3d.material(s3d.box(f"diploma_folder_{idx}", 260, 180, 24), *LEATHER),
                x=dx,
                y=60,
                z=740,
            )
            parts.append(folder)
            card = s3d.at(
                s3d.material(s3d.box(f"brass_name_card_{idx}", 140, 44, 16), *BRASS),
                x=dx,
                y=-140,
                z=740,
            )
            parts.append(card)

    return s3d.assembly("ev_graduation_gear_honor_roll_table", *parts)
