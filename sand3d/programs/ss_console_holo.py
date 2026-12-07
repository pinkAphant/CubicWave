"""ss_console_holo: 500 x 500 x 1200 faceted holo pedestal, 40 kg dynamic prop.

holo_base (slate octagon polygon(8, 300) x 220, z 0..220) carries the mass;
holo_column (chalk octagon polygon(8, 180) x 800, z 220..1020); holo_crown
(slate octagon polygon(8, 500) x 60, z 1020..1080) defines the 500 x 500
envelope; holo_emit (light #19e0cf, octagon polygon(8, 420) x 120,
z 1080..1200, no_collider) is the emitter stage. Stacked octagon facets, no
cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
EMIT = ("light", "#19e0cf")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "holo_base",
    "mass_kg": {"holo_base": 40.0},
    "root_extras": {
        "propRole": "holo_console",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["holo_emit"],
}


def build():
    base = s3d.material(
        s3d.at(s3d.extrude("holo_base", s3d.polygon(8, 300), 220), z=0), *SLATE
    )
    column = s3d.material(
        s3d.at(s3d.extrude("holo_column", s3d.polygon(8, 180), 800), z=220),
        *CHALK, roughness=0.9,
    )
    crown = s3d.material(
        s3d.at(s3d.extrude("holo_crown", s3d.polygon(8, 500), 60), z=1020), *SLATE
    )
    emit = s3d.material(
        s3d.at(s3d.extrude("holo_emit", s3d.polygon(8, 420), 120), z=1080),
        *EMIT, emission=1.0,
    )
    return s3d.assembly("ss_console_holo", base, column, crown, emit)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_console_holo_0.5x0.5x1.2.glb")
