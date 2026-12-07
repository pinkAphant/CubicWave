"""camp_cooler_hard_chest — 660x410x440 mm red/white hard-shell camping ice cooler.

Chamfered red glossy_plastic hollow body (32 mm insulated walls, open white
interior tub), molded white side swing carry handles, brass drain plug, and a
thick white hinged lid with 4 recessed cupholder rings, joint lid_hinge
(revolute axis -X, range 0..105 deg). Smashable dynamic prop (6 kg).
"""
import sand3d as s3d

RED = ("glossy_plastic", "#C63B32")
WHITE = ("glossy_plastic", "#F2EFE9")
BRASS = ("brass", "#D8A84E")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "cooler_body",
    "mass_kg": {"cooler_body": 6.0},
    "root_extras": {"propRole": "camp_cooler", "socketType": "storage", "contactDots": []},
}


def build():
    # hollow insulated red body, crisp open top
    with s3d.facets(8):
        body = s3d.box("cooler_body", 640, 390, 360)
    cavity = s3d.at(s3d.box("body_cavity", 576, 326, 340), z=32)
    body = s3d.cut(body, cavity)
    s3d.at(body, x=0, y=0, z=0)
    s3d.material(body, *RED)

    # white interior tub nested into the cavity floor
    tub = s3d.box("interior_tub", 570, 320, 290)
    tub_cav = s3d.at(s3d.box("tub_cavity", 546, 296, 280), z=24)
    tub = s3d.cut(tub, tub_cav)
    tub = s3d.at(tub, x=0, y=0, z=30)
    s3d.material(tub, *WHITE)

    # brass drain plug low on the front face
    with s3d.facets(8):
        plug = s3d.cylinder("drain_plug", 36, 30)
    plug = s3d.at(plug, rx=90, x=200, y=-175, z=60)
    s3d.material(plug, *BRASS)

    # molded white side swing carry handles
    handles = []
    for side, xc in (("west", -1), ("east", 1)):
        bar = s3d.box(f"handle_bar_{side}", 14, 200, 24)
        bar = s3d.at(bar, x=xc * 323, y=0, z=206)
        s3d.material(bar, *WHITE)
        handles.append(bar)
        for tag, yc in (("front", -90), ("rear", 90)):
            pivot = s3d.box(f"handle_pivot_{side}_{tag}", 12, 20, 56)
            pivot = s3d.at(pivot, x=xc * 316, y=yc, z=170)
            s3d.material(pivot, *WHITE)
            handles.append(pivot)

    # thick white hinged lid with 4 recessed cupholder rings
    lid = s3d.box("cooler_lid", 660, 410, 80)
    for i, cx in enumerate((-180, -60, 60, 180)):
        with s3d.facets(8):
            well = s3d.cylinder(f"cupwell_{i}", 76, 22)
        well = s3d.at(well, x=cx, y=-100, z=58)
        lid = s3d.cut(lid, well)
    lid = s3d.at(lid, x=0, y=0, z=360)
    s3d.material(lid, *WHITE)
    lid_group = s3d.group("lid_group", lid)

    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(body, "+Y+Z"), axis="-X", range=(0, 105))

    return s3d.assembly("camp_cooler_hard_chest", body, tub, plug, *handles, lid_group)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_cooler_hard_chest.glb")
