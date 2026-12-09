"""Tall pyramid-style outdoor patio flame heater with central quartz tube."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
ALU = ("aluminium", "#C8D0D8")
GLASS = ("glass", "#E6F4FA")
FLAME = ("light", "#FF7B24")


def build():
    parts = []
    with s3d.facets(8):
        # Louvered cabinet base seated at z=0
        base = s3d.at(s3d.material(s3d.box("heater_base", 540, 540, 480), *STEEL), z=0)
        parts.append(base)
        for i in range(4):
            louver = s3d.at(s3d.material(s3d.box(f"louver_{i}", 480, 560, 24), *ALU), z=120 + i * 90)
            parts.append(louver)

        # 4 tapered aluminium struts rising to z=2220
        for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
            strut = s3d.at(
                s3d.material(s3d.box(f"strut_{i}", 36, 36, 1740), *ALU),
                x=sx * 220,
                y=sy * 220,
                z=480,
            )
            parts.append(strut)

        # Central quartz tube and glowing flame core
        tube = s3d.at(s3d.material(s3d.cylinder("quartz_tube", 110, 1280), *GLASS), z=520)
        flame = s3d.at(s3d.material(s3d.cylinder("flame_core", 64, 1120), *FLAME), z=560)
        parts.extend([tube, flame])

        # Top pyramid cap
        cap = s3d.at(s3d.material(s3d.wedge("pyramid_cap", 540, 540, 220, top=40), *ALU), z=2000)
        parts.append(cap)

    return s3d.assembly("cozy_patio_heater_pyramid_glass", *parts)
