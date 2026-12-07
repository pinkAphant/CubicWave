"""Pedestrian park triumphal gateway arch on a 6000x1500 mm footprint (h=4800 mm):
two concrete piers with marble base trim and capitals flanking a 3600 mm opening,
faceted arched lintel beam, stepped marble pediment, twin brass globe lanterns."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
MARBLE = ("marble", "#D8D2C4")
BRASS = ("brass", "#C9963B")
GLOBE = ("light", "#FFE9B0")

PIER_X = 2400
PIER_H = 3400


def build():
    parts = []

    for side, sx in [("left", -1), ("right", 1)]:
        trim = s3d.at(s3d.box(f"marble_base_trim_{side}", 1200, 1500, 300),
                      x=sx * PIER_X, z=0)
        parts.append(s3d.material(trim, *MARBLE))
        pier = s3d.at(s3d.chamfer(s3d.box(f"concrete_pier_{side}", 1160, 1160, PIER_H - 540), 30),
                      x=sx * PIER_X, z=300)
        parts.append(s3d.material(pier, *CONCRETE))
        capital = s3d.at(s3d.chamfer(s3d.box(f"marble_capital_{side}", 1180, 1440, 240), 30),
                         x=sx * PIER_X, z=PIER_H - 240)
        parts.append(s3d.material(capital, *MARBLE))

    # faceted arched lintel beam spanning the opening
    beam = s3d.at(s3d.box("arch_lintel_beam", 6000, 1240, 1100), z=3000)
    with s3d.facets(16):
        arch_cut = s3d.cylinder("arch_soffit_cut", 3920, 1400)
    beam = s3d.cut(beam, s3d.at(arch_cut, rx=90, x=0, y=700, z=1938))
    beam = s3d.material(beam, *CONCRETE)
    parts.append(beam)

    ped_lo = s3d.at(s3d.box("pediment_lower", 5200, 1320, 200), z=4100)
    parts.append(s3d.material(ped_lo, *MARBLE))
    ped_hi = s3d.at(s3d.chamfer(s3d.box("pediment_upper", 4400, 1220, 200), 20), z=4300)
    parts.append(s3d.material(ped_hi, *MARBLE))

    for side, sx in [("left", -1), ("right", 1)]:
        stem = s3d.at(s3d.cylinder("lantern_stem_" + side, 140, 200),
                      x=sx * PIER_X, z=4300)
        parts.append(s3d.material(stem, *BRASS))
        with s3d.facets(12):
            globe = s3d.sphere(f"lantern_globe_{side}", 300)
        globe = s3d.at(globe, x=sx * PIER_X, z=4500)
        parts.append(s3d.material(globe, *GLOBE))

    return s3d.assembly("mon_triumphal_arch_park_gate", *parts)
