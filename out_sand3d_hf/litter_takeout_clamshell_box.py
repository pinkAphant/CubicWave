"""litter_takeout_clamshell_box — white foam fast-food clamshell with real hinged top lid (180x180x88 mm).

Tapered-look chamfered hollow bottom tray (180x180x44, 12 mm walls, open interior well via
`s3d.shell`) and a matching inverted top dome lid hinged along the rear edge via
s3d.joint('lid_hinge', ..., axis='-X', range=(0, 120)). Dynamic physics prop, 0.2 kg.
"""
import sand3d as s3d

W, D, T = 180, 180, 44

FOAM = ("foam", "#F2EFE6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "clamshell_tray",
    "mass_kg": {"clamshell_tray": 0.2},
    "root_extras": {"propRole": "litter_takeout_clamshell_box", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    tray = s3d.at(s3d.box("clamshell_tray", W, D, T), z=0)
    tray = s3d.chamfer(tray, 12, edges="all")
    tray = s3d.shell(tray, 12, open="+Z")
    tray = s3d.material(tray, *FOAM)

    lid_shell = s3d.at(s3d.box("clamshell_lid_shell", W, D, T), z=T)
    lid_shell = s3d.shell(lid_shell, 12, open="-Z")
    lid = s3d.group("clamshell_lid", s3d.material(lid_shell, *FOAM))
    s3d.joint("lid_hinge", lid, on=s3d.bbox(tray, "+Z-Y"),
              kind="revolute", axis="-X", range=(0, 120))

    return s3d.assembly("litter_takeout_clamshell_box", tray, lid)
