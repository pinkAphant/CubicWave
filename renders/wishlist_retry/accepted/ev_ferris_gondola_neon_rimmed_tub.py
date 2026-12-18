"""Sleek dark fiberglass-look tub gondola with magenta LED chase strips and visor."""
import sand3d as s3d

DARK_TUB = ("painted_metal", "#22262E")
NEON_MAGENTA = ("light", "#FF44AA")
STEEL = ("steel", "#3A404A")
TINTED_GLASS = ("glass", "#2A3442")

WIDTH = 1480
DEPTH = 1280
HEIGHT = 1860


def build():
    parts = []
    with s3d.facets(12):
        # Suspension trunnion yoke & overhead crossbar at z=0..1860
        for side, sx in [("left", -1), ("right", 1)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trunnion_strut_{side}", 64, 1520), *STEEL), x=sx * 620, y=0, z=280))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trunnion_hub_{side}", 110, 90), *STEEL), x=sx * 620, y=0, z=1080, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("overhead_crossbar", WIDTH, 110, 64), *STEEL), x=0, y=0, z=HEIGHT - 64))

        # Sleek 12-facet fiberglass-look tub (1480 x 1280 x 620)
        tub_outer = s3d.at(s3d.material(s3d.box("gondola_tub_outer", WIDTH, DEPTH, 620), *DARK_TUB), x=0, y=0, z=180)
        tub_cav = s3d.at(s3d.box("gondola_tub_cavity", WIDTH - 120, DEPTH - 120, 520), x=0, y=0, z=280)
        parts.append(s3d.cut(tub_outer, tub_cav))

        # Magenta LED chase strips along upper rim
        for side, sy in [("front", -1), ("back", 1)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"neon_strip_{side}", WIDTH - 40, 24, 36), *NEON_MAGENTA), x=0, y=sy * (DEPTH // 2 - 10), z=770))
        for side, sx in [("left", -1), ("right", 1)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"neon_strip_{side}", 24, DEPTH - 40, 36), *NEON_MAGENTA), x=sx * (WIDTH // 2 - 10), y=0, z=770))

        # Tinted windshield visor canopy
        parts.append(s3d.at(s3d.material(s3d.box("visor_canopy", WIDTH - 160, DEPTH - 200, 420), *TINTED_GLASS), x=0, y=0, z=800))

    return s3d.assembly("ev_ferris_gondola_neon_rimmed_tub", *parts)
