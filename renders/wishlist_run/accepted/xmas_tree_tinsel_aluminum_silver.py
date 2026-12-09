"""Vintage 1960s silver aluminum tinsel Christmas tree with color-wheel spotlight."""
import math
import sand3d as s3d

WIDTH = 860
DEPTH = 860
HEIGHT = 1800

CHROME = ("chrome", "#dce2e8")
ALUM = ("aluminium", "#d0d5dc")
FOIL = ("chrome", "#e2e8f0")
PINK_LIGHT = ("light", "#ec4899")


def build():
    parts = []
    # Tripod chrome wire stand at z=0
    with s3d.facets(8):
        for i in range(3):
            ang = i * 120
            rad = math.radians(ang)
            leg = s3d.wire(
                f"tripod_leg_{i}",
                [(0, 0, 120), (int(220 * math.cos(rad)), int(220 * math.sin(rad)), 12)],
                16,
            )
            parts.append(s3d.material(leg, *CHROME))

        # Tapered central aluminum pole
        pole = s3d.at(s3d.cone("tinsel_pole", 48, 1560, d2=16), z=120)
        parts.append(s3d.material(pole, *ALUM))

        # Floor color-wheel spotlight at z=0
        spotlight = s3d.at(s3d.cylinder("color_wheel_spotlight", 140, 24), x=240, y=-240, z=0)
        parts.append(s3d.material(spotlight, *PINK_LIGHT))

    # 24 angled radial foil-needle branches (stepped in Z to avoid coplanar overlap)
    with s3d.facets(6):
        for i in range(24):
            t = i / 23.0
            bz = int(260 + t * 1320)
            radius = int(420 * (1.0 - t * 0.88))
            if radius < 40:
                radius = 40
            ang = i * (360.0 / 8.0) + (i // 8) * 15.0
            rad = math.radians(ang)
            bx = int(radius * math.cos(rad))
            by = int(radius * math.sin(rad))
            branch = s3d.at(
                s3d.cone(f"foil_branch_{i}", 64, max(80, radius), d2=10),
                x=bx,
                y=by,
                z=bz,
                rx=90,
                rz=ang,
            )
            parts.append(s3d.material(branch, *FOIL))

    # Star topper at z=1800
    with s3d.facets(8):
        star = s3d.at(s3d.sphere("tinsel_star", 80), z=HEIGHT - 80)
        parts.append(s3d.material(star, *CHROME))

    return s3d.assembly("xmas_tree_tinsel_aluminum_silver", *parts)
