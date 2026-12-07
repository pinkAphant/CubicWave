"""Antique oak roadside icebox refrigerator with brass strap hinges and raised legs (780x560x1320 mm)."""
import sand3d as s3d

OAK = ("oak", "#7C5530")
BRASS = ("brass", "#C29B44")
TIN = ("brushed_steel", "#8C9298")


def build():
    parts = []
    for sx in (-340, 340):
        for sy in (-230, 230):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 68, 68, 120), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_body", 780, 540, 1160), *OAK), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("top_crown", 810, 570, 45), *OAK), z=1275))
    # Upper ice compartment door + lower food door
    parts.append(s3d.at(s3d.material(s3d.box("door_top", 690, 32, 420), *OAK), y=-276, z=810))
    parts.append(s3d.at(s3d.material(s3d.box("door_bot", 690, 32, 620), *OAK), y=-276, z=160))
    # Brass strap hinges & latches
    for hz in (240, 680, 880, 1140):
        parts.append(s3d.at(s3d.material(s3d.box(f"hinge_{hz}", 95, 16, 26), *BRASS), x=315, y=-292, z=hz))
    for lz in (460, 1010):
        parts.append(s3d.at(s3d.material(s3d.box(f"latch_{lz}", 42, 26, 68), *BRASS), x=-315, y=-296, z=lz))
    asm = s3d.assembly("rusted_fridge_vintage_icebox", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
