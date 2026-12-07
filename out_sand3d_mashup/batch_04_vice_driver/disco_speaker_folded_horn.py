"""Horn-loaded folded-bass club subwoofer cabinet (760x720x920mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#1C2026")
TRIM = ("painted_metal", "#38B6FF")
NEON = ("light", "#FFE45E")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Heavy folded-horn club bass bin with flared throat
    parts.append(s3d.material(s3d.box("plinth_1", 760, 720, 60), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("outer_cab_2", 760, 720, 860), *CAB), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("throat_l_3", 120, 40, 720), *TRIM), x=-280, y=-362, z=130))
    parts.append(s3d.at(s3d.material(s3d.box("throat_r_4", 120, 40, 720), *TRIM), x=280, y=-362, z=130))
    parts.append(s3d.at(s3d.material(s3d.box("baffle_5", 320, 120, 560), *CONE), y=-320, z=210))
    parts.append(s3d.at(s3d.material(s3d.box("top_glow_6", 680, 26, 48), *NEON), y=-366, z=860))
    return s3d.assembly("disco_speaker_folded_horn", *parts)
