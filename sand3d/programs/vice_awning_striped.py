"""vice_awning_striped — scalloped storefront awning (3000 x 950 x 700, 24 kg).

The canopy is six sloped strips (one quad profile extruded 500 per bay): cream
strips join the "body" together with the scalloped valance (six shallow arcs
dipping 60); the pink strips are their own node, and a brass rail edges the front.
Spans one 3000 wall bay exactly. Wall socket, no IK dots.
"""
import json
import math

import sand3d as s3d
from sand3d import materials as _smat

# --- exporter compatibility (see swarm report): look() pops "kind" but
# export_khr._density() reads it back — restore it in memory only.
if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look
    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values
    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 3000, 950, 700
# canopy cross-section: 150 thick at the front edge, sloping up to the wall
SLOPE = lambda: s3d.poly([(0, 0), (950, 200), (950, 450), (0, 150)])
HALF, DEPTH = 250, 60                                  # scallop half-chord, dip
SCAL_R = (HALF * HALF + DEPTH * DEPTH) / (2 * DEPTH)   # 550.833
SCAL_C = SCAL_R - DEPTH                                # 490.833 (above baseline)
SCAL_A = math.degrees(math.atan2(SCAL_C, HALF))        # 63.02

VALANCE = lambda: s3d.poly([(-1500, 250), (1500, 250), (1500, 60)]
                           + [s3d.arc((1250 - 500 * k, 60 + SCAL_C), SCAL_R,
                                      360 - SCAL_A, 180 + SCAL_A)
                              for k in range(6)]
                           + [(-1500, 60)])

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 24.0},
    "root_extras": {
        "propRole": "awning_striped",
        "socketType": "wall",
        "contactDots": [],
    },
}


def build():
    cream = pink = None
    for i, xc in enumerate((-1250, -750, -250, 250, 750, 1250)):
        name = "body" if i == 1 else "canopy_strip"     # first cream strip leads the join
        strip = s3d.extrude(name, SLOPE(), 500)
        strip = s3d.at(strip, rx=90, rz=90, x=xc - 250, y=-475, z=250)
        if i % 2:                                       # cream bays join the body
            cream = strip if cream is None else s3d.join(cream, strip)
        else:
            pink = strip if pink is None else s3d.join(pink, strip)
    s3d.material(pink, "plastic", color="#ff9fb6")

    valance = s3d.extrude("valance", VALANCE(), 40)
    valance = s3d.at(valance, rx=90, y=-435)            # y -475..-435, z 0..250
    body = s3d.join(cream, valance)
    s3d.material(body, "painted_metal", color="#f0e9d8")

    rail = s3d.wire("front_rail", [(-1500, -455, 235), (1500, -455, 235)], 30)
    s3d.material(rail, "brass")

    return s3d.assembly("vice_awning_striped", body, pink, rail)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_awning_striped.glb")
