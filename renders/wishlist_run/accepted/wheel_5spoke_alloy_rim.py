"""240x640x640 mm 5-spoke alloy sports wheel and tire seated at z=0."""
import sand3d as s3d

WIDTH = 240
DIAM = 640
RIM_D = 460
RIM_W = 200
HUB_D = 120
HUB_T = 24
SPOKE_W = 48
SPOKE_T = 22

TIRE = ("rubber", "#1e2024")
ALU = ("aluminium", "#c8d0d6")
DARK = ("painted_metal", "#23262a")


def build():
    with s3d.facets(14):
        # Low-profile tire: outer barrel + inner shoulder rings (hollowed center)
        outer = s3d.at(s3d.cylinder("tire_outer", DIAM, WIDTH), z=DIAM // 2, rx=90)
        inner = s3d.at(s3d.cylinder("tire_inner_cut", RIM_D, WIDTH + 20), z=DIAM // 2, rx=90)
        tire = s3d.material(s3d.cut(outer, inner), *TIRE)

        # Rim barrel + recessed center cap + 5 lug nuts
        rim = s3d.at(s3d.cylinder("rim_barrel", RIM_D, RIM_W), z=DIAM // 2, rx=90)
        rim = s3d.material(rim, *ALU)

        hub = s3d.at(s3d.cylinder("center_cap", HUB_D, HUB_T), z=DIAM // 2, rx=90)
        hub = s3d.material(hub, *DARK)

        parts = [tire, rim, hub]
        for i in range(5):
            import math
            ang = math.radians(i * 72)
            lx = int(round(85 * math.cos(ang)))
            lz = DIAM // 2 + int(round(85 * math.sin(ang)))
            with s3d.facets(6):
                lug = s3d.at(s3d.cylinder(f"lug_nut_{i}", 22, 14), x=lx, z=lz, rx=90)
            parts.append(s3d.material(lug, *DARK))

        # 5 tapered spokes connecting hub to rim inner edge
        for i in range(5):
            import math
            ang = i * 72
            spoke = s3d.at(
                s3d.box(f"spoke_{i}", SPOKE_W, SPOKE_T, 185),
                z=DIAM // 2,
                rz=ang,
            )
            parts.append(s3d.material(spoke, *ALU))

    return s3d.assembly("wheel_5spoke_alloy_rim", *parts)
