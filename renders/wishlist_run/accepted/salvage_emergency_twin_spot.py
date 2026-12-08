"""salvage_emergency_twin_spot — 380x160x320 mm wall-mount twin-head emergency battery light.

`painted_metal` (#cfc6b2) steel battery cabinet topped by two swiveling `plastic`
(#24262a) PAR36 spotlights with `light` (#fff4cc) lenses.
"""
import sand3d as s3d

METAL = ("painted_metal", "#cfc6b2")
SPOT = ("plastic", "#24262a")
LENS = ("light", "#fff4cc")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 9.0},
    "root_extras": {"propRole": "salvage_emergency_twin_spot", "socketType": "wall", "contactDots": []},
}


def build():
    body = s3d.at(s3d.material(s3d.box("body", 380, 160, 120), *METAL), z=0)
    body = s3d.chamfer(body, 8)
    parts = [body]

    with s3d.facets(14):
        for i, xc in enumerate((-95, 95)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spot_{i}", 110, 130), *SPOT), x=xc, z=190))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lens_{i}", 96, 12), *LENS), x=xc, z=308))

    return s3d.assembly("salvage_emergency_twin_spot", *parts)
