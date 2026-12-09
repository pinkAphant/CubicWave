"""Barded steel jousting carousel steed with brass chanfron crest and velvet caparison."""
import sand3d as s3d

STEEL = ("steel", "#9EA6B0")
BRASS = ("brass", "#D4A83A")
VELVET = ("velvet", "#7A1C2B")
DARK = ("painted_metal", "#2A2E36")

WIDTH = 700
DEPTH = 1580
HEIGHT = 2150


def build():
    parts = []
    with s3d.facets(12):
        # Brass carousel pole & base plinth (z=0..2150)
        pole_base = s3d.at(s3d.material(s3d.cylinder("carousel_pole_base", 260, 60), *BRASS), x=0, y=0, z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("carousel_brass_pole", 56, 2090), *BRASS), x=0, y=0, z=60)
        parts.extend([pole_base, pole])

        # Armored warhorse body (z=780..1360)
        horse_body = s3d.at(s3d.material(s3d.box("warhorse_steel_body", 340, 860, 380), *STEEL), x=0, y=0, z=820)
        horse_chest = s3d.at(s3d.material(s3d.box("warhorse_chest", 380, 260, 420), *STEEL), x=0, y=-380, z=840)
        horse_neck = s3d.at(s3d.material(s3d.box("warhorse_neck", 220, 260, 360), *STEEL), x=0, y=-520, z=1120, rx=20)
        horse_head = s3d.at(s3d.material(s3d.box("warhorse_head", 180, 320, 200), *STEEL), x=0, y=-680, z=1380)
        parts.extend([horse_body, horse_chest, horse_neck, horse_head])

        # Brass chanfron crest & helmet plume (z=1580..2150)
        chanfron = s3d.at(s3d.material(s3d.box("brass_chanfron_crest", 60, 240, 120), *BRASS), x=0, y=-760, z=1460)
        plume_base = s3d.at(s3d.material(s3d.box("plume_crown", 80, 120, 60), *BRASS), x=0, y=-580, z=1560)
        plume = s3d.at(s3d.material(s3d.box("velvet_plume", 56, 140, 530), *VELVET), x=0, y=-560, z=1620)
        parts.extend([chanfron, plume_base, plume])

        # Velvet caparison saddle drape & 4 armored legs
        caparison = s3d.at(s3d.material(s3d.box("velvet_caparison", 380, 560, 260), *VELVET), x=0, y=0, z=740)
        parts.append(caparison)

        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.material(s3d.box(f"warhorse_leg_{sx}_{sy}", 90, 90, 820), *STEEL),
                    x=sx * 120,
                    y=sy * 280,
                    z=0,
                )
                parts.append(leg)

    return s3d.assembly("ev_carousel_ride_armored_warhorse", *parts)
