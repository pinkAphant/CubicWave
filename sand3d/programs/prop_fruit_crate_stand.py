"""prop_fruit_crate_stand — 1100 x 650 x 950 tiered wooden bodega produce crate stand."""
import sand3d as s3d

W, D, H = 1100, 650, 950
WOOD = ("oak", "#b07d4f")
ORANGE = ("plastic", "#f97316")
LIME = ("plastic", "#65a30d")
APPLE = ("plastic", "#dc2626")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 32.0},
    "colliderMode": "box",
    "no_collider": ["or_0", "lm_0", "ap_0"],
    "root_extras": {"propRole": "fruit_crate_stand", "socketType": "sidewalk"},
}


def build():
    # Two stacked/stepped wooden crates on A-frame legs
    crate_low = s3d.at(s3d.box("body", W, 380, 340), x=0, y=-135, z=120)
    crate_hi = s3d.at(s3d.box("crate_hi", W, 360, 340), x=0, y=145, z=480)
    legs = [
        s3d.at(s3d.box(f"leg_{i}", 60, 60, 480), x=lx, y=ly, z=0)
        for i, (lx, ly) in enumerate(((-490, -240), (490, -240), (-490, 260), (490, 260)))
    ]
    body = s3d.material(s3d.join(crate_low, crate_hi, *legs), *WOOD)

    # Low-poly faceted fruit clusters sitting inside crates (up to z = 950 mm)
    oranges = s3d.material(
        s3d.join(*[s3d.at(s3d.extrude(f"or_{i}", s3d.polygon(6, 130), 110), x=-360 + i * 140, y=-140, z=460) for i in range(4)]),
        *ORANGE,
    )
    limes = s3d.material(
        s3d.join(*[s3d.at(s3d.extrude(f"lm_{i}", s3d.polygon(6, 120), 110), x=140 + i * 140, y=-140, z=460) for i in range(3)]),
        *LIME,
    )
    apples = s3d.material(
        s3d.join(*[s3d.at(s3d.extrude(f"ap_{i}", s3d.polygon(6, 130), 130), x=-380 + i * 150, y=145, z=820) for i in range(6)]),
        *APPLE,
    )
    return s3d.assembly("prop_fruit_crate_stand", body, oranges, limes, apples)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_fruit_crate_stand.glb")
