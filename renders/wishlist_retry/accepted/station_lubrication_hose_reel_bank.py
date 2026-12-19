"""station_lubrication_hose_reel_bank — 960x460x680 mm triple-reel overhead lube and air hose bank.

`painted_metal` (#2e5896) steel frame holding three `rubber` (#1e2024) spooled reels
with `brass` (#d4a83c) dispensing guns (s3d.facets(12)).
"""
import sand3d as s3d

W, D, H = 960, 460, 680
FRAME = ("painted_metal", "#2e5896")
HOSE = ("rubber", "#1e2024")
BRASS = ("brass", "#d4a83c")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "frame_post_0",
    "mass_kg": {"frame_post_0": 55.0},
    "root_extras": {"propRole": "lube_hose_reel_bank", "socketType": "power", "contactDots": []},
}


def build():
    parts = []
    # steel frame: two end posts + top beam
    for i, x in enumerate((-W / 2 + 20, W / 2 - 20)):
        parts.append(s3d.material(s3d.at(s3d.box(f"frame_post_{i}", 40, 40, H), x=x, z=0), *FRAME))
    parts.append(s3d.material(s3d.at(s3d.box("frame_top_beam", W - 80, 40, 40), z=H - 40), *FRAME))
    parts.append(s3d.material(s3d.at(s3d.box("frame_mid_rail", W - 80, 20, 20), z=300), *FRAME))
    # three spooled reels with brass dispensing guns
    with s3d.facets(12):
        for i, x in enumerate((-280, 0, 280)):
            reel = s3d.at(s3d.cylinder(f"reel_{i}", 240, 120), x=x, z=420, rx=90)
            parts.append(s3d.material(reel, *HOSE))
            gun = s3d.at(s3d.cylinder(f"gun_{i}", 40, 120), x=x, y=-140, z=300)
            parts.append(s3d.material(gun, *BRASS))
    return s3d.assembly("station_lubrication_hose_reel_bank", *parts)
