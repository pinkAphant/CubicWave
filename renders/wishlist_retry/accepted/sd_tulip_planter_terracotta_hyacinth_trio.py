"""Trio of terracotta spring bulb pots on oak slatted tray."""
import sand3d as s3d

TRAY_W = 780
TRAY_D = 260
TRAY_H = 36
POT_DIA = 150
POT_H = 120
SOIL_H = 16
STEM_H = 140
BLOOM_D = 96

OAK = ("oak", "#8F643E")
TERRA = ("ceramic", "#C4643B")
SOIL = ("soil", "#3B281C")
HYAC = ("plastic", "#9868E8")
TULIP = ("plastic", "#F498B8")
LEAF = ("leaf", "#3A7A34")


def build():
    parts = []
    # Oak slatted saucer tray (780 x 260 x 36)
    for sy in (-100, 0, 100):
        slat = s3d.at(
            s3d.material(s3d.box(f"tray_slat_{sy}", TRAY_W, 70, TRAY_H), *OAK),
            y=sy,
            z=0,
        )
        parts.append(slat)

    # Three terracotta pots with hyacinths and tulips
    with s3d.facets(8):
        for idx, px in enumerate((-260, 0, 260)):
            pot = s3d.at(
                s3d.material(s3d.cylinder(f"terracotta_pot_{idx}", POT_DIA, POT_H), *TERRA),
                x=px,
                z=TRAY_H,
            )
            soil = s3d.at(
                s3d.material(s3d.cylinder(f"soil_bed_{idx}", POT_DIA - 16, SOIL_H), *SOIL),
                x=px,
                z=TRAY_H + POT_H - 4,
            )
            stem = s3d.at(
                s3d.material(s3d.cylinder(f"stem_{idx}", 16, STEM_H), *LEAF),
                x=px,
                z=TRAY_H + POT_H + 8,
            )
            bloom_mat = HYAC if idx == 1 else TULIP
            bloom = s3d.at(
                s3d.material(s3d.sphere(f"bloom_{idx}", BLOOM_D), *bloom_mat),
                x=px,
                z=TRAY_H + POT_H + 8 + STEM_H - 12,
            )
            parts.extend([pot, soil, stem, bloom])

    return s3d.assembly("sd_tulip_planter_terracotta_hyacinth_trio", *parts)
