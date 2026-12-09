"""Stylized low-poly stage deck dual microphone boom stand with pop filter (680x680x1650 mm)."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
CHROME = ("chrome", "#C6CDD4")
FOAM = ("foam", "#1E2024")
MESH = ("fabric", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        # Weighted tripod base + 3 splayed legs
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 260, 36), *STEEL), z=0))
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 28, 28, 220), *STEEL), x=0, y=120, z=18, rx=-32, rz=i * 120))
        # Vertical pole + telescoping boom arm
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 34, 1480), *STEEL), z=36))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boom_arm", 24, 420), *CHROME), x=0, y=0, z=1520, rx=90))
        # Shock-mount mic clip + capsule + acoustic pop filter
        parts.append(s3d.at(s3d.material(s3d.cylinder("shock_mount", 68, 48), *FOAM), x=0, y=420, z=1500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mic_capsule", 44, 160), *CHROME), x=0, y=420, z=1490))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pop_filter", 150, 16), *MESH), x=0, y=340, z=1500, rx=90))
    asm = s3d.assembly("ev_stage_deck_dual_mic_boom_stand", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
