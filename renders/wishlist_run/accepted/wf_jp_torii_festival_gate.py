"""Vermilion shrine torii gate with stone bases and curved kasagi (2600x520x2550 mm)."""
import sand3d as s3d

VERMILION = ("painted_metal", "#C8281E")
STONE = ("concrete", "#42464B")
DARK = ("painted_metal", "#1E2024")


def build():
    parts = []
    for sx in (-1020, 1020):
        parts.append(s3d.at(s3d.material(s3d.box(f"stone_base_{sx}", 340, 340, 160), *STONE), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"pillar_{sx}", 220, 220, 2180), *VERMILION), x=sx, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("nuki_beam", 2480, 140, 140), *VERMILION), z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("gakuzuka_plaque", 220, 120, 260), *DARK), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("shimaki_beam", 2560, 260, 120), *VERMILION), z=2300))
    parts.append(s3d.at(s3d.material(s3d.box("kasagi_top", 2600, 320, 130), *DARK), z=2420))
    return s3d.assembly("wf_jp_torii_festival_gate", *parts)
