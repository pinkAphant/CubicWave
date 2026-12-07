"""5-spoke aftermarket alloy sport wheel rim with stepped chrome lip and hub bore."""
import math
import sand3d as s3d

ALU = ("aluminium", "#CFD6DC")
CHROME = ("chrome", "#E2E6EC")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    with s3d.facets(16):
        barrel = s3d.at(
            s3d.material(s3d.tube("alloy_barrel", 454, 410, 210), *ALU),
            z=230, rx=90,
        )
        chrome_lip = s3d.at(
            s3d.material(s3d.tube("chrome_outer_lip", 460, 416, 20), *CHROME),
            y=-186, z=230, rx=90,
        )
        parts.extend([barrel, chrome_lip])

    with s3d.facets(12):
        hub = s3d.at(
            s3d.material(s3d.cylinder("center_hub_bore", 142, 130), *ALU),
            y=-10, z=230, rx=90,
        )
        center_cap = s3d.at(
            s3d.material(s3d.cylinder("center_cap", 68, 14), *STEEL),
            y=-136, z=230, rx=90,
        )
        parts.extend([hub, center_cap])

    with s3d.facets(6):
        for i in range(5):
            deg = i * 72
            rad = math.radians(deg)
            lx = round(48 * math.cos(rad))
            lz = 230 + round(48 * math.sin(rad))
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"lug_pocket_{i}", 22, 18), *CHROME),
                    x=lx, y=-136, z=lz, rx=90,
                )
            )

    for i in range(5):
        deg = i * 72 + 36
        rad = math.radians(deg)
        sx = round(136 * math.cos(rad))
        sz = 230 + round(136 * math.sin(rad))
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"alloy_spoke_{i}", 168, 28, 44), *ALU),
                x=sx, y=-146, z=sz, ry=-deg,
            )
        )

    return s3d.assembly("garage_wheel_rim_alloy", *parts)
