"""Vintage 1950s iron-lung negative-pressure respirator (880x2050x1340mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#7A9688")
RUBBER = ("rubber", "#222426")
GLASS = ("glass", "#CDE4EA")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_base", 620, 1180), *STEEL), y=180, z=120))
        parts.append(s3d.at(s3d.material(s3d.dome("tank_dome", 620, 220), *STEEL), y=180, z=1300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_seal", 340, 160), *RUBBER), y=-160, z=1080, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("porthole_l", 140, 40), *GLASS), x=-140, y=-120, z=920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("porthole_r", 140, 40), *GLASS), x=140, y=-120, z=920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bellows_pump", 420, 320), *RUBBER), y=-220, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_l", 180, 40), *RUBBER), x=-320, y=180, z=90, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_r", 180, 40), *RUBBER), x=320, y=180, z=90, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_1", 90, 620), *RUBBER), x=-220, y=-100, z=680, ry=-35))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_2", 90, 620), *RUBBER), x=220, y=-100, z=680, ry=35))
    return s3d.assembly("cryo_iron_lung_bellows", *parts)
