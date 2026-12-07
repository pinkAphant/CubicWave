"""jobsite_tool_chest: 1100 x 600 x 680 steel tool chest, 65 kg, hinged lid.

Joined chassis "body" (safety orange painted_metal) with the interior bay cut
by s3d.shell(body, 28, open='+Z') so the lid overlaps the top; the lid leaf is
a steel slab with a recessed top panel and a toe kick cut, hinged on the body's
back-top edge (+Y+Z) so it swings up and over like a chest lid. ONE static
`body` + one lid leaf.
"""
import sand3d as s3d

W, D, H = 1100, 600, 680

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 65.0, "lid_hinge": 25.0},
    "root_extras": {
        "propRole": "jobsite_tool_chest",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.material(s3d.box("body", W, D, H), "painted_metal", color="#d96b27")
    body = s3d.chamfer(body, 12)
    # interior bay: x -470..470, y -290..290, z 100..620
    body = s3d.shell(body, 28, open="+Z")
    # recessed toe kick cut into the lid's underside
    body = s3d.cut(body, s3d.at(s3d.box("kick_cut", 920, 560, 24),
                               x=0, y=-10, z=620))
    lid = s3d.material(s3d.at(s3d.box("lid", W, D, 52), y=-300, z=680),
                       "steel", roughness=0.9)
    lid = s3d.chamfer(lid, 8)
    # recessed top panel and toe kick cut into the lid's top and underside
    lid = s3d.cut(lid, s3d.at(s3d.box("lid_panel_recess", 840, 520, 18),
                             x=0, y=-300, z=662))
    lid = s3d.cut(lid, s3d.at(s3d.box("lid_kick_recess", 920, 560, 24),
                             x=0, y=-300, z=680))
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"), axis="X", range=(0, 95))
    return s3d.assembly("jobsite_tool_chest", body, lid)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/jobsite_tool_chest.glb")
