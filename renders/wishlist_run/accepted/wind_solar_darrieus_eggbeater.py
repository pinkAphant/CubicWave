"""Vertical-axis Darrieus eggbeater wind turbine on a tripod."""
import math
import sand3d as s3d

STEEL = ("steel", "#52565C")
BRUSHED = ("brushed_steel", "#969CA2")
ALU = ("aluminium", "#B0B6BC")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            ang = i * 120
            rad = 620
            x = int(round(rad * math.cos(math.radians(ang))))
            y = int(round(rad * math.sin(math.radians(ang))))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 1020), *STEEL), x=x, y=y, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_pad_{i}", 120, 24), *STEEL), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_hub", 180, 120), *STEEL), z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vertical_mast", 90, 1840), *BRUSHED), z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("generator_drum", 340, 320), *BRUSHED), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 140, 60), *STEEL), z=2840))

    # Two bowed airfoil blades sweeping top-to-bottom
    for i, (bx, by) in enumerate(((560, 0), (-560, 0))):
        with s3d.facets(6):
            blade = s3d.material(s3d.cylinder(f"bowed_blade_{i}", 44, 1680), *ALU)
        parts.append(s3d.at(blade, x=bx, y=by, z=1120))
        for j, bz in enumerate((1120, 2760)):
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_strut_{i}_{j}", 580, 36, 36), *ALU), x=bx // 2, y=by, z=bz))

    return s3d.assembly("wind_solar_darrieus_eggbeater", *parts)
