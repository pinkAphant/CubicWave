"""Roadside corrugated fuel-attendant booth with propped-up awning shutter and service counter (2200x1950x2420 mm)."""
import sand3d as s3d

OCHRE = ("painted_metal", "#B68838")
GALV = ("brushed_steel", "#92989E")
PINE = ("pine", "#8A6C48")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("floor", 2100, 1650, 80), *PINE))
    # Walls with wide front serving window
    parts.append(s3d.at(s3d.material(s3d.box("wl", 32, 1620, 2120), *OCHRE), x=-1035, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wr", 32, 1620, 2120), *OCHRE), x=1035, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wb", 2080, 32, 2060), *GALV), y=805, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_lower", 2080, 32, 980), *OCHRE), y=-805, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("counter", 2140, 320, 44), *PINE), y=-880, z=1050))
    # Propped-open corrugated awning shutter + 2 prop sticks
    parts.append(s3d.at(s3d.material(s3d.box("awning", 1980, 860, 26), *GALV), y=-1180, z=1960, rx=-20))
    for sx in (-880, 880):
        parts.append(s3d.at(s3d.material(s3d.box(f"prop_{sx}", 34, 34, 920), *PINE), x=sx, y=-1040, z=1080, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("roof", 2240, 1860, 32), *GALV), z=2240, rx=-6))
    asm = s3d.assembly("corrugated_shack_trading_booth", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
