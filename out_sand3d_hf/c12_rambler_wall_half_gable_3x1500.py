"""C12 3000x220x1500 mm right-triangle half-gable attic wall seated at z=0 matching exact 6:12 roof pitch (rises from z=0 at -X to z=1500 mm at +X): extruded triangular sage `pine` (#95a193) siding core with angled white `birch` (#f2efe8) rake frieze board and recessed louvered gable vent."""
import math

import sand3d as s3d

SIDE, T, RISE = 3000, 220, 1500
SIDE_C = SIDE / 2
RISE_C = RISE / 2
GABLE_W = 200
GABLE_H = 500
GABLE_T = 30
PINE = ("pine", "#95a193")
BIRCH = ("birch", "#f2efe8")
VENT_D = 300
VENT_T = 20
LOUVER_W = 15
LOUVER_H = 200
LOUVER_PITCH = 20

PIECE_META = {
    "roles": {
        "siding_core": "wall_panel",
        "frieze_board": "trim",
        "gable_vent": "vent",
    },
    "clicks": [
        {"role": "vent_handle", "pos": (0.0, 0.0, 0.0), "anchor": "center"},
    ],
}


def build():
    # Extrude the triangular core along Y so its apex sits at y=+T and the base spans x in [-SIDE_C, +SIDE_C] (z=0 at -X, z=RISE_C at +X)
    core = s3d.at(
        s3d.extrude("siding_core", s3d.poly([(-SIDE_C, 0), (SIDE_C, 0), (0, RISE_C)]), T),
        rx=90,
        y=T / 2,
    )
    s3d.material(core, *PINE)

    # Angled white frieze board runs along Y so its top reaches y=+T (z=T at -X, z=T+GABLE_H at +X)
    frieze = s3d.at(
        s3d.extrude("frieze_board", s3d.poly([(-SIDE_C, 0), (SIDE_C, 0), (0, GABLE_H)]), T),
        rx=90,
        y=T / 2,
    )
    s3d.material(frieze, *BIRCH)

    # Cut the recessed gable vent slot (y=-100..+100, z=1490..1500) and its front panel
    vent_cut = s3d.at(s3d.box("vent_cut", GABLE_W, VENT_D, VENT_T), x=0, y=0, z=RISE_C - VENT_T)
    vent_panel = s3d.at(s3d.box("vent_panel", GABLE_W, 20, VENT_T), x=0, y=0, z=RISE_C - VENT_T)
    core = s3d.cut(core, vent_cut, vent_panel)
    s3d.material(core, *PINE)

    # Cut the louvers into the frieze board
    louvers = None
    for i in range(12):
        louver = s3d.at(
            s3d.box("frieze_louver", LOUVER_W, VENT_D - 40, LOUVER_H),
            x=0,
            y=0,
            z=RISE_C - VENT_T - 10,
        )
        louvers = louver if louvers is None else s3d.join(louvers, louver)
    louvers = s3d.at(louvers, x=0, y=0, z=RISE_C - VENT_T - 10)
    s3d.material(louvers, *BIRCH)
    frieze = s3d.cut(frieze, louvers)

    # Cut the gable vent slot and its front panel
    vent_cut = s3d.at(s3d.box("gable_vent_cut", GABLE_W, VENT_D, VENT_T), x=0, y=0, z=RISE_C - VENT_T)
    vent_panel = s3d.at(s3d.box("gable_vent_panel", GABLE_W, 20, VENT_T), x=0, y=0, z=RISE_C - VENT_T)
    frieze = s3d.cut(frieze, vent_cut, vent_panel)
    s3d.material(frieze, *BIRCH)

    return s3d.assembly("c12_rambler_wall_half_gable_3x1500", core, frieze)
