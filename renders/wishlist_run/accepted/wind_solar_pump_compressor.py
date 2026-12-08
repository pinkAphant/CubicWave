"""Direct-drive wind-powered air compressor tower with 8-blade rotor and receiver tank."""
import math
import sand3d as s3d

STEEL = ("steel", "#6D4128")
ROTOR = ("brushed_steel", "#969CA2")
TANK = ("painted_metal", "#B32B24")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    # 4-leg lattice mast (1250 x 1250 footprint)
    for sx in (-560, 560):
        for sy in (-560, 560):
            parts.append(s3d.at(s3d.material(s3d.box(f"mast_leg_{sx}_{sy}", 70, 70, 2100), *STEEL), x=sx, y=sy, z=0))
    for rz in (520, 1120, 1720):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_x_{rz}", 1120, 44, 44), *STEEL), y=560, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_y_{rz}", 44, 1120, 44), *STEEL), x=560, z=rz))

    # Horizontal air receiver tank at z=120..460
    with s3d.facets(16):
        tank = s3d.material(s3d.cylinder("air_receiver_tank", 340, 1080), *TANK)
        parts.append(s3d.at(tank, x=-540, z=290, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_valve", 48, 120), *BRASS), x=540, z=290, ry=90))

    # Generator housing + crank rod connecting rotor to tank
    parts.append(s3d.at(s3d.material(s3d.box("generator_housing", 260, 260, 260), *STEEL), z=1840))
    parts.append(s3d.at(s3d.material(s3d.box("crank_rod", 44, 44, 1560), *ROTOR), x=-120, z=290))

    # 8-blade rotor on nacelle at z=2200..2600
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 180, 260), *STEEL), y=130, z=2400, rx=90))
    for i in range(8):
        ang = i * 45
        rad = math.radians(ang)
        bx = int(round(260 * math.sin(rad)))
        bz = 2400 + int(round(260 * math.cos(rad)))
        parts.append(s3d.at(s3d.material(s3d.box(f"rotor_blade_{i}", 90, 20, 420), *ROTOR), x=bx, y=-110, z=bz - 210, ry=-ang))

    return s3d.assembly("wind_solar_pump_compressor", *parts)
