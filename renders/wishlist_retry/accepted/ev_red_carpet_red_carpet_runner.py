"""1500x3000x36 mm stylized low-poly red carpet (red carpet runner) seated at z=0.

Plush 3000 mm `velvet` (#a81820) VIP red-carpet runner with bevelled `brass`
(#d4a83a) threshold anchor bars at both ends. Author in mm with `s3d.facets(12)`
(<= 320 tris) and distinct named sand3d materials.
"""
import sand3d as s3d

W, L, H = 1500, 3000, 36
VELVET = ("velvet", "#a81820")
BRASS = ("brass", "#d4a83a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "plush_velvet_runner",
    "mass_kg": {"plush_velvet_runner": 22.0},
    "root_extras": {"propRole": "red_carpet_runner", "socketType": "floor", "contactDots": []},
}


def build():
    s3d.facets(12)
    # plush runner: 1420 wide, inset from the brass bars, top at z=30
    runner = s3d.at(s3d.material(s3d.box("plush_velvet_runner", 1420, L - 120, 30), *VELVET), z=0)

    # bevelled brass threshold anchor bars at both ends, full 1500 wide, top at z=36
    bar_f = s3d.at(s3d.material(s3d.box("threshold_bar_front", W, 60, H), *BRASS), y=-(L / 2 - 30), z=0)
    bar_b = s3d.at(s3d.material(s3d.box("threshold_bar_back", W, 60, H), *BRASS), y=(L / 2 - 30), z=0)

    return s3d.assembly("ev_red_carpet_red_carpet_runner", runner, bar_f, bar_b)
