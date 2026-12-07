"""Stepped marble and brass pomegranate incense censer with hollow crimson ceramic bowl, slotted vents, and crowned finial."""
import math
import sand3d as s3d

MARBLE = ("marble", "#EAE4DC")
BRASS = ("brass", "#D6A84C")
CERAMIC = ("ceramic", "#9E1F32")
LIGHT = ("light", "#FF9A3C")


def build():
    parts = []
    # Stepped marble plinth at z=0..50
    parts.append(
        s3d.at(
            s3d.material(s3d.box("censer_plinth_low", 260, 260, 26), *MARBLE),
            z=0,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("censer_plinth_top", 220, 220, 24), *MARBLE),
            z=26,
        )
    )

    with s3d.facets(8):
        # Brass pedestal stem at z=50..130
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("brass_pedestal_base", 150, 22), *BRASS),
                z=50,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("brass_pedestal_stem", 64, 58), *BRASS),
                z=72,
            )
        )

        # Hollow crimson ceramic bowl (outer d=200, h=110) with carved interior at z=130..240
        bowl_outer = s3d.at(
            s3d.material(s3d.cone("censer_bowl", 120, 110, d2=200), *CERAMIC),
            z=130,
        )
        bowl_cut = s3d.at(
            s3d.cone("censer_bowl_cavity", 80, 96, d2=160),
            z=154,
        )
        parts.append(s3d.cut(bowl_outer, bowl_cut))

        # Glowing ember disc inside bowl at z=154..170
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("ember_glow_core", 96, 16), *LIGHT),
                z=154,
            )
        )

        # Slotted brass dome lid (open-vented crown) seated on bowl rim at z=240..340
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("dome_rim_collar", 208, 18), *BRASS),
                z=240,
            )
        )
        # 6 arched brass ribs forming open-vented dome cage
        for i in range(6):
            ang = i * 60
            rx_off = int(round(72 * math.cos(math.radians(ang))))
            ry_off = int(round(72 * math.sin(math.radians(ang))))
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"dome_rib_{i}", 18, 18, 86), *BRASS),
                    x=rx_off,
                    y=ry_off,
                    z=258,
                    rz=ang,
                )
            )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("dome_crown_ring", 156, 16), *BRASS),
                z=344,
            )
        )
        # Pomegranate calyx finial at z=360..420
        parts.append(
            s3d.at(
                s3d.material(s3d.cone("calyx_finial", 56, 60, d2=22), *CERAMIC),
                z=360,
            )
        )

    return s3d.assembly("pom_pomegranate_incense_censer", *parts)
