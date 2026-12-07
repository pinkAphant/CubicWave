"""Hunched bandit-masked raccoon prowling near trash cans at z=0 (260x740x340mm)."""
import sand3d as s3d

FUR_GREY = ("fabric", "#7A746E")
RING_LIGHT = ("fabric", "#B8B4AE")
VELVET_BLK = ("velvet", "#222428")
PAW_DARK = ("rubber", "#24262A")
EYE_BLK = ("glossy_plastic", "#121416")


def build():
    parts = []
    # Four dark clawed paws at z=0
    for sx in (-66, 66):
        for sy in (-120, 90):
            parts.append(s3d.at(s3d.material(s3d.box(f"paw_{sx}_{sy}", 48, 70, 86), *PAW_DARK), x=sx, y=sy, z=0))

    # Stout arched pear-shaped grey-brown torso (y=-160..+160, z=80..340, width=260)
    parts.append(s3d.at(s3d.material(s3d.box("raccoon_torso", 260, 320, 260), *FUR_GREY), y=0, z=80))

    # Head, lowered pointed wedge snout, white muzzle, bandit mask, eyes, rounded ears
    parts.append(s3d.at(s3d.material(s3d.box("raccoon_head", 136, 110, 100), *FUR_GREY), y=180, z=120))
    parts.append(s3d.at(s3d.material(s3d.wedge("raccoon_snout", 66, 76, 56, top=14), *RING_LIGHT), y=260, z=124))
    parts.append(s3d.at(s3d.material(s3d.box("bandit_mask", 142, 34, 34), *VELVET_BLK), y=224, z=166))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 14, 14, 14), *EYE_BLK), x=-32, y=236, z=176))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 14, 14, 14), *EYE_BLK), x=32, y=236, z=176))
    parts.append(s3d.at(s3d.material(s3d.box("ear_left", 32, 24, 38), *FUR_GREY), x=-46, y=180, z=216))
    parts.append(s3d.at(s3d.material(s3d.box("ear_right", 32, 24, 38), *FUR_GREY), x=46, y=180, z=216))

    # Chunky horizontal tail built from 7 alternating dark/light faceted rings (Y=-440..+298 = 738 mm)
    with s3d.facets(6):
        for i in range(7):
            mat = VELVET_BLK if (i % 2 == 0) else RING_LIGHT
            dia = 96 - i * 6
            ry_pos = -140 - i * 42
            ring = s3d.material(s3d.cylinder(f"tail_ring_{i+1}", dia, 46), *mat)
            parts.append(s3d.at(ring, y=ry_pos, z=140, rx=90))

    return s3d.assembly("wild_raccoon_foraging", *parts)
