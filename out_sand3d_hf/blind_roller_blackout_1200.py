"""blind_roller_blackout_1200 — charcoal blackout roller shade blind with cassette housing.

1200x72x1480mm, wall back at +Y, front at -Y. Rounded aluminium top cassette box
(1200x72x72mm at z=1408..1480, aluminium #3D4249); taut matte charcoal blackout fabric drop
sheet (1180x12x1400mm, fabric #343A42) with weighted bottom hem rail and chrome pull tab
gliding vertically via s3d.joint('shade_raise', shade_panel, kind='prismatic', axis='Z',
range=(0, 1280)).
"""
import sand3d as s3d

W, T, H = 1200, 72, 1480
ALU = ("aluminium", "#3D4249")
FABRIC = ("fabric", "#343A42")
CHROME = ("chrome", "#C8CCD2")

PIECE_META = {
    "mass_kg": {"shade_raise": 9.5},
}


def build():
    cassette = s3d.material(
        s3d.at(s3d.box("cassette", W, T, 72), y=0, z=H - 72), *ALU
    )
    cassette = s3d.chamfer(cassette, 8, edges="all")

    hem = s3d.material(
        s3d.at(s3d.box("hem_rail", 1170, 20, 34), y=-10, z=0), *ALU
    )
    panel = s3d.material(
        s3d.at(s3d.box("blackout_panel", 1180, 12, 1400), y=-2, z=30), *FABRIC
    )
    tab = s3d.material(
        s3d.at(s3d.box("pull_tab", 46, 8, 70), y=-20, z=10), *CHROME
    )
    shade_panel = s3d.group("shade_panel", hem, panel, tab)
    s3d.joint(
        "shade_raise",
        shade_panel,
        on=s3d.bbox(cassette, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1280),
    )

    return s3d.assembly("blind_roller_blackout_1200", cassette, shade_panel)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_roller_blackout_1200.glb")
