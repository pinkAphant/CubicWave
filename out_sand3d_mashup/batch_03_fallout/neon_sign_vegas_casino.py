"""New Vegas stepped-gold casino strip neon pylon sign (2100x760x4100mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4B225A")
NEON1 = ("light", "#FFD848")
NEON2 = ("light", "#FF42A8")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 2100, 760, 320), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pylon_spine", 540, 420, 3780), *BODY), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("panel_1", 1980, 280, 540), *BODY), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_1", 1860, 310, 220), *NEON1), z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("panel_2", 1806, 280, 540), *BODY), z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_2", 1686, 310, 220), *NEON2), z=2260))
    parts.append(s3d.at(s3d.material(s3d.box("panel_3", 1512, 280, 540), *BODY), z=2900))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_3", 1392, 310, 220), *NEON1), z=3060))
    return s3d.assembly("neon_sign_vegas_casino", *parts)
