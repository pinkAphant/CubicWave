"""prop_trash_can_mesh — 550 x 550 x 950 green slatted street trash bin with tied bag."""
import sand3d as s3d

W, D, H = 550, 550, 950
BIN_GREEN = ("painted_metal", "#1e6b3a")
BAG_DARK = ("plastic", "#202428")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 18.0},
    "colliderMode": "box",
    "root_extras": {"propRole": "trash_can", "socketType": "sidewalk"},
}


def build():
    # Base plinth + 12-sided slatted body + top rolled rim (12-gon vertex-aligned to 550 x 550)
    plinth = s3d.at(s3d.extrude("body", s3d.polygon(12, 440), 70), z=0)
    drum = s3d.at(s3d.extrude("drum", s3d.polygon(12, 490), 620), z=70)
    rim = s3d.at(s3d.extrude("rim", s3d.polygon(12, 550), 65), z=690)
    ribs = [
        s3d.at(s3d.box(f"rib_{i}", 34, 520, 560), rz=i * 30, z=90)
        for i in range(6)
    ]
    body = s3d.material(s3d.join(plinth, drum, rim, *ribs), *BIN_GREEN)

    # Overflowing tied trash bag mound + knot reaching exact z = 950 mm
    bag_base = s3d.at(s3d.extrude("bag_mound", s3d.polygon(8, 430), 140), z=740)
    bag_neck = s3d.at(s3d.extrude("bag_neck", s3d.polygon(6, 150), 70), z=880)
    bag = s3d.material(s3d.join(bag_base, bag_neck), *BAG_DARK)
    return s3d.assembly("prop_trash_can_mesh", body, bag)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_trash_can_mesh.glb")
