"""ss_tank_oxygen: 400 x 400 x 1200 faceted O2 tank, 28 kg dynamic prop.

Boolean-free build: tank_body is an octagon prism (d=388, chalk, z 0..1160)
carrying the mass; the teal tank_band (octagon d=400 x 40, z 500..540) is proud
over the body and sets the x/y envelope. The top is an 8-facet slate ring
(octagon d=400 minus octagon d=160, z 1160..1200) whose open bore holds the
brass tank_valve (octagon d=100 x 36, z 1164..1200, no_collider). The old slate
foot, pocket cuts and gauge slot are dropped. convexHull collider mode comes
from the queue.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")
BRASS = ("brass", "#c9a24a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "tank_body",
    "mass_kg": {"tank_body": 28.0},
    "root_extras": {
        "propRole": "o2_tank",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["tank_valve"],
}


def build():
    body = s3d.material(s3d.extrude("tank_body", s3d.polygon(8, 388), 1160),
                        *CHALK, roughness=0.9)

    # proud band: d=400 over the d=388 body, flush with the envelope
    band = s3d.material(
        s3d.at(s3d.extrude("tank_band", s3d.polygon(8, 400), 40), z=500), *TEAL
    )

    # collar: 8-facet ring wall, bore open from the top (s3d.tube would be 64-seg)
    collar = s3d.material(
        s3d.at(s3d.extrude("tank_collar",
                           s3d.polygon(8, 400) - s3d.polygon(8, 160), 40), z=1160),
        *SLATE
    )

    valve = s3d.material(
        s3d.at(s3d.extrude("tank_valve", s3d.polygon(8, 100), 36), z=1164), *BRASS
    )

    return s3d.assembly("ss_tank_oxygen", body, band, collar, valve)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_tank_oxygen_1.2m.glb")
