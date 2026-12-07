"""Salvaged 55-gallon oil drum smelter on rebar legs with side blower pipe 760x760x1520 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#7C3B28")
STEEL = ("steel", "#454A50")
EMBER = ("light", "#FF5A18")
PIPE = ("brushed_steel", "#6C7278")


def build():
    parts = []
    for lx, ly in ((-240, -240), (240, -240), (-240, 240), (240, 240)):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 48, 48, 280), *STEEL), x=lx, y=ly, z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 620, 880), *DRUM), z=260))
        parts.append(s3d.at(s3d.material(s3d.torus("drum_rib_1", 640, 26), *STEEL), z=520))
        parts.append(s3d.at(s3d.material(s3d.torus("drum_rib_2", 640, 26), *STEEL), z=840))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_pipe", 180, 140, 380), *PIPE), z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("fire_slot", 280, 80, 180), *EMBER), y=-290, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("blower_pipe", 220, 70, 70), *PIPE), x=360, z=380))
    return s3d.assembly("furnace_oil_drum_smelter", *parts)
