"""ss_canister_fuel: 500 x 500 x 1000 faceted octagon fuel drum, 65 kg dynamic prop.

Boolean-free build: canister_body is an octagon prism (d=488, chalk, z 0..940)
inset 6 mm per corner under the envelope; canister_collar is an 8-facet ring
(octagon d=500 minus octagon d=240, orange, z 940..1000) whose open bore shows
the body top; canister_valve is a small brass octagon prism (d=120, z 960..1000)
standing inside the bore (no_collider). The old recessed teal label bands and
the pocket-and-hole detailing are dropped. convexHull collider mode comes from
the queue.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")
BRASS = ("brass", "#c9a24a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "canister_body",
    "mass_kg": {"canister_body": 65.0},
    "root_extras": {
        "propRole": "fuel_canister",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["canister_valve"],
}


def build():
    # body stops at the collar's underside (z=940) so no top faces are coplanar
    body = s3d.material(s3d.extrude("canister_body", s3d.polygon(8, 488), 940),
                        *CHALK, roughness=0.9)

    # collar: 8-facet ring wall, bore open from the top (s3d.tube would be 64-seg)
    collar = s3d.material(
        s3d.at(s3d.extrude("canister_collar",
                           s3d.polygon(8, 500) - s3d.polygon(8, 240), 60), z=940),
        *ORANGE
    )

    valve = s3d.material(
        s3d.at(s3d.extrude("canister_valve", s3d.polygon(8, 120), 40), z=960), *BRASS
    )

    return s3d.assembly("ss_canister_fuel", body, collar, valve)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_canister_fuel_1m.glb")
