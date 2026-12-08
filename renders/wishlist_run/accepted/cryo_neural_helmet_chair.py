"""Retro-sci-fi neural-link reclining chair with lowered VR helmet seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
LEATHER = ("leather", "#6E4228")
BRUSHED = ("brushed_steel", "#9EA4AA")
CYAN = ("light", "#88EEFF")


def build():
    parts = []
    # Heavy steel base frame at z=0..120
    parts.append(s3d.at(s3d.material(s3d.box("chair_base_frame", 880, 960, 120), *STEEL), z=0))

    # Leather recliner seat, backrest, and armrests
    parts.append(s3d.at(s3d.material(s3d.box("leather_seat_cushion", 720, 680, 180), *LEATHER), y=-60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("leather_backrest", 720, 180, 760), *LEATHER), y=320, z=300, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("leather_armrest_l", 120, 560, 220), *LEATHER), x=-400, y=-40, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("leather_armrest_r", 120, 560, 220), *LEATHER), x=400, y=-40, z=300))

    # Rear stanchion column rising to z=1680
    parts.append(s3d.at(s3d.material(s3d.box("stanchion_column", 140, 140, 1560), *STEEL), y=400, z=120))

    # Suspended domed brushed_steel electrode helmet with glowing cyan visor
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.dome("vr_helmet_dome", 420, 260), *BRUSHED), y=120, z=1280))
        parts.append(s3d.at(s3d.material(s3d.box("vr_helmet_visor", 320, 40, 110), *CYAN), y=-80, z=1360))

    return s3d.assembly("cryo_neural_helmet_chair", *parts)
