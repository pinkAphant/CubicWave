"""Cray-style octagonal supercomputer column with cushioned bench skirt."""
import sand3d as s3d

DARK = ("painted_metal", "#2a2d32")
RED = ("painted_metal", "#b83228")
COPPER = ("copper", "#c67b48")
STEEL = ("steel", "#3a3f45")


def build():
    parts = []
    # Circular cushioned bench skirt at z=0 (d=1100, h=460)
    with s3d.facets(16):
        skirt = s3d.at(
            s3d.material(s3d.cylinder("octagonal_bench_skirt", 1100, 460), *DARK),
            z=0,
        )
        parts.append(skirt)

    # 8-sided red-and-black vertical processor core (z=460..1680)
    with s3d.facets(8):
        core = s3d.at(
            s3d.material(s3d.cylinder("processor_core", 760, 1220), *RED),
            z=460,
        )
        parts.append(core)

    # Exposed copper busbars & steel top cap
    for i in range(8):
        import math
        ang = math.radians(i * 45)
        bx = int(round(390 * math.cos(ang)))
        by = int(round(390 * math.sin(ang)))
        bar = s3d.at(
            s3d.material(s3d.box(f"copper_busbar_{i}", 44, 44, 1120), *COPPER),
            x=bx,
            y=by,
            z=480,
        )
        parts.append(bar)

    with s3d.facets(8):
        top_cap = s3d.at(
            s3d.material(s3d.cylinder("top_cap", 820, 80), *STEEL),
            z=1600,
        )
        parts.append(top_cap)

    return s3d.assembly("tape_cray_octagonal_node", *parts)
