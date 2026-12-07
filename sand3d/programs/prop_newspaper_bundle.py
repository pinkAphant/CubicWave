"""prop_newspaper_bundle — 420 x 340 x 240 folded street newspaper stack."""
import sand3d as s3d

W, D, H = 420, 340, 240
PAPER_A = ("plastic", "#e5e7eb")
PAPER_B = ("plastic", "#cbd5e1")
TWINE = ("plastic", "#b45309")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 4.5},
    "colliderMode": "box",
    "root_extras": {"propRole": "newspaper_bundle", "socketType": "sidewalk"},
}


def build():
    base_sheet = s3d.material(s3d.at(s3d.box("body", W, D, 36), x=0, y=0, z=0), *PAPER_A)
    layers = [base_sheet]
    for i in range(1, 6):
        z0 = i * 36
        yaw = (i % 3 - 1) * 4
        box = s3d.at(s3d.box(f"sheet_{i}", 360, 280, 36), x=(i % 2) * 6 - 3, y=(i % 3) * 4 - 4, z=z0, rz=yaw)
        layers.append(s3d.material(box, *PAPER_A))
    top_fold = s3d.material(
        s3d.at(s3d.box("top_fold", 340, 260, 24), x=8, y=0, z=216, rz=-5),
        *PAPER_A,
    )
    body = s3d.join(layers[0], *layers[1:], top_fold)
    twine = s3d.material(s3d.at(s3d.box("twine", 40, D, 224), x=0, y=0, z=0), *TWINE)
    return s3d.assembly("prop_newspaper_bundle", body, twine)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_newspaper_bundle.glb")
