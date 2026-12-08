"""Stylized low-poly vertical flame projector with dual propane canisters."""
import sand3d as s3d

STEEL = ("steel", "#262A2F")
BRASS = ("brass", "#D4A83A")
TANK = ("painted_metal", "#3A424A")

WIDTH = 460
DEPTH = 460
HEIGHT = 680


def build():
    parts = []
    # Perforated steel pyrotechnic flame projector box (460 x 460 x 420 at z=0)
    box_outer = s3d.at(
        s3d.material(s3d.box("projector_box", WIDTH, DEPTH, 420), *STEEL),
        z=0,
    )
    box_cav = s3d.at(
        s3d.box("projector_cav", WIDTH - 48, DEPTH - 48, 360),
        z=48,
    )
    parts.append(s3d.cut(box_outer, box_cav))

    # Dual propane canisters flanking the projector box at x=+-200 (spanning 460 mm)
    with s3d.facets(12):
        for side, cx in [("left", -200), ("right", 200)]:
            tank = s3d.at(
                s3d.material(s3d.cylinder(f"propane_tank_{side}", 60, 340), *TANK),
                x=cx,
                y=0,
                z=40,
            )
            parts.append(tank)

    # Top brass burner nozzle reaching z=680
    with s3d.facets(12):
        nozzle_base = s3d.at(
            s3d.material(s3d.cylinder("burner_nozzle_base", 120, 80), *BRASS),
            x=0,
            y=0,
            z=420,
        )
        nozzle_tip = s3d.at(
            s3d.material(s3d.cone("burner_nozzle_tip", 100, 180, d2=36), *BRASS),
            x=0,
            y=0,
            z=500,
        )
        parts.extend([nozzle_base, nozzle_tip])

    return s3d.assembly("ev_laser_fx_vertical_flame_unit", *parts)
