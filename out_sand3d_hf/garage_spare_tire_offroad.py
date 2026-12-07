"""Mounted knobby off-road car wheel and tire with 16 tread lugs and 5-lug gunmetal rim."""
import math
import sand3d as s3d

RUBBER = ("rubber", "#1D1F22")
GUNMETAL = ("painted_metal", "#565E66")
CHROME = ("chrome", "#DCE2E8")


def build():
    parts = []
    # For rx=90, y= sets +Y end; y=h//2 centers symmetrically around y=0
    with s3d.facets(16):
        tire = s3d.at(
            s3d.material(s3d.tube("offroad_tire_carcass", 700, 420, 280), *RUBBER),
            y=140, z=370, rx=90,
        )
        rim = s3d.at(
            s3d.material(s3d.cylinder("gunmetal_offroad_rim", 436, 180), *GUNMETAL),
            y=90, z=370, rx=90,
        )
        parts.extend([tire, rim])

    for i in range(16):
        deg = i * 22.5
        rad = math.radians(deg)
        lx = round(354 * math.cos(rad))
        lz = 370 + round(354 * math.sin(rad))
        ly = -65 if (i % 2 == 0) else 65
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"tread_lug_{i}", 32, 126, 56), *RUBBER),
                x=lx, y=ly, z=lz, ry=-deg,
            )
        )

    with s3d.facets(8):
        hub_boss = s3d.at(
            s3d.material(s3d.cylinder("center_hub_boss", 140, 210), *GUNMETAL),
            y=105, z=370, rx=90,
        )
        parts.append(hub_boss)

    with s3d.facets(6):
        for i in range(5):
            deg = i * 72
            rad = math.radians(deg)
            nx = round(102 * math.cos(rad))
            nz = 370 + round(102 * math.sin(rad))
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"lug_nut_{i}", 24, 24), *CHROME),
                    x=nx, y=-86, z=nz, rx=90,
                )
            )

    return s3d.assembly("garage_spare_tire_offroad", *parts)
