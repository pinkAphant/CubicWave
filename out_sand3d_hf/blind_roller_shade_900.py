"""blind_roller_shade_900 — pull-down fabric roller window shade.

900x68x1260mm, window back at +Y, front at -Y. Twin painted_metal end brackets supporting a
horizontal 12-facet fabric-wrapped roller tube (d=56mm L=880mm at z=1204..1260, s3d.facets(12),
fabric #EAE4D7) with right beaded pull loop; smooth taut hanging shade panel (880x12x1190mm,
fabric #EDE8DC) weighted with a beveled aluminium hem bar and center pull ring sliding
up-and-down via s3d.joint('shade_raise', shade_panel, kind='prismatic', axis='Z',
range=(0, 1080)).
"""
import sand3d as s3d

W, T, H = 900, 68, 1260
METAL = ("painted_metal", "#F1F3F4")
ROLLER = ("fabric", "#EAE4D7")
FABRIC = ("fabric", "#EDE8DC")
ALU = ("aluminium", "#C8CCD2")

PIECE_META = {
    "mass_kg": {"shade_raise": 4.2},
}


def build():
    bracket_l = s3d.material(
        s3d.at(s3d.box("bracket_l", 34, T, 90), x=-W / 2 + 17, y=0, z=H - 90), *METAL
    )
    bracket_r = s3d.material(
        s3d.at(s3d.box("bracket_r", 34, T, 90), x=+W / 2 - 17, y=0, z=H - 90), *METAL
    )

    with s3d.facets(12):
        tube = s3d.material(
            s3d.at(s3d.cylinder("roller_tube", 56, 860), ry=90, x=-430, y=0,
                    z=1232),
            *ROLLER,
        )
        with s3d.facets(8):
            loop = s3d.material(
                s3d.at(s3d.torus("bead_loop", 50, 8), x=+W / 2 - 40, y=0, z=1150), *ROLLER
            )

    hem = s3d.material(
        s3d.at(s3d.box("hem_bar", 870, 18, 30), y=-6, z=0), *ALU
    )
    hem = s3d.chamfer(hem, 5, edges="all")
    knob = s3d.material(
        s3d.at(s3d.cylinder("pull_knob", 24, 12), ry=90, y=-21, z=15),
        *ALU,
    )
    panel = s3d.material(
        s3d.at(s3d.box("shade_panel", 880, 12, 1190), y=-2, z=30), *FABRIC
    )
    shade_panel = s3d.group("shade_panel", hem, knob, panel)
    s3d.joint(
        "shade_raise",
        shade_panel,
        on=s3d.bbox(tube, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1080),
    )

    return s3d.assembly(
        "blind_roller_shade_900", bracket_l, bracket_r, tube, loop, shade_panel
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_roller_shade_900.glb")
