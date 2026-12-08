"""station_lubrication_hose_reel_bank — 960x460x680 mm triple-reel overhead lube and air hose bank.

`painted_metal` (#2e5896) steel frame holding three `rubber` (#1e2024) spooled reels with
`brass` (#d4a83c) dispensing guns (`s3d.facets(12)`).
"""
import sand3d as s3d

FRAME = ("painted_metal", "#2E5896")
HOSE = ("rubber", "#1E2024")
BRASS = ("brass", "#D4A83C")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 48.0},
    "root_extras": {"propRole": "station_lubrication_hose_reel_bank", "socketType": "station", "contactDots": []},
}


def build():
    parts = []
    # steel frame: two end posts + top beam
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 40, 40, 680), *FRAME), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 960, 60, 60), *FRAME), z=620))
    # three spooled reels with brass dispensing guns
    with s3d.facets(12):
        for i, rx in enumerate((-280, 0, 280)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reel_{i}", 220, 120), *HOSE), x=rx, z=380, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gun_{i}", 40, 120), *BRASS), x=rx, y=-120, z=300))
    return s3d.assembly("station_lubrication_hose_reel_bank", *parts)
