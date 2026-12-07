"""blind_bamboo_porch_1200 — woven pine-reed roll-up sun shade for porch or sunroom windows.

1200x85x1600mm, wall back at +Y, front at -Y. Top pine headbar with twin brass pulley hooks
(pine #B98E59, brass #CCA03D); moving textured horizontal reed-ribbed drop panel (1200x16x1480mm
with a 75mm-diameter rolled bottom coil cylinder, s3d.facets(10), pine #C49B66) raising along Z via
s3d.joint('shade_raise', reed_shade, kind='prismatic', axis='Z', range=(0, 1320)).
"""
import sand3d as s3d

W, T, H = 1200, 85, 1600
PINE = ("pine", "#B98E59")
BRASS = ("brass", "#CCA03D")
REED = ("pine", "#C49B66")

PIECE_META = {
    "mass_kg": {"shade_raise": 28.0},
}


def build():
    headbar = s3d.material(
        s3d.at(s3d.box("headbar", W, 85, 100), y=0, z=H - 100), *PINE
    )
    hook_l = s3d.material(
        s3d.at(s3d.box("pulley_hook_l", 80, 20, 80), x=-440, y=-32.5, z=H - 180),
        *BRASS,
    )
    hook_r = s3d.material(
        s3d.at(s3d.box("pulley_hook_r", 80, 20, 80), x=+440, y=-32.5, z=H - 180),
        *BRASS,
    )

    panel = s3d.material(
        s3d.at(s3d.box("reed_panel", W, 14, 1480), y=-1, z=20), *REED
    )
    ribs = [
        s3d.material(
            s3d.at(s3d.box("reed_rib", W - 40, 16, 24), y=-3, z=170 + i * 164),
            *REED,
        )
        for i in range(8)
    ]
    with s3d.facets(10):
        coil = s3d.material(
            s3d.at(s3d.cylinder("bottom_coil", 75, W - 40), ry=90, x=-580, y=0,
                    z=37.5), *REED,
        )
    reed_shade = s3d.group("reed_shade", panel, *ribs, coil)
    s3d.joint(
        "shade_raise",
        reed_shade,
        on=s3d.bbox(headbar, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1320),
    )

    return s3d.assembly(
        "blind_bamboo_porch_1200",
        headbar,
        hook_l,
        hook_r,
        reed_shade,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_bamboo_porch_1200.glb")
