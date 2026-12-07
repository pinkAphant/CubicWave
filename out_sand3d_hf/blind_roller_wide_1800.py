"""blind_roller_wide_1800 — wide linen-weave living-room roller shade blind.

1800x76x1620mm, window back at +Y, front at -Y. White aluminium cassette valance
(1800x76x76mm at z=1544..1620, aluminium #EFF1F2) with side chain loop; warm oatmeal fabric
drop screen (1780x12x1535mm, fabric #D7CEBE) with weighted oak hem dowel raising cleanly via
s3d.joint('shade_raise', shade_panel, kind='prismatic', axis='Z', range=(0, 1400)).
"""
import sand3d as s3d

W, T, H = 1800, 76, 1620
ALU = ("aluminium", "#EFF1F2")
FABRIC = ("fabric", "#D7CEBE")
OAK = ("oak", "#A57848")
STEEL = ("brushed_steel", "#B9BEC4")

PIECE_META = {
    "mass_kg": {"shade_raise": 14.0},
}


def build():
    valance = s3d.material(
        s3d.at(s3d.box("cassette_valance", W, T, 76), y=0, z=H - 76), *ALU
    )
    chain = s3d.material(
        s3d.at(s3d.box("chain_loop", 14, 10, 260), x=+W / 2 - 30, y=-34,
               z=1350, anchor=None), *STEEL,
    )

    with s3d.facets(12):
        dowel = s3d.material(
            s3d.at(s3d.cylinder("oak_hem_dowel", 34, 1760), ry=90, x=-880, y=-6,
                    z=17),
            *OAK,
        )
    panel = s3d.material(
        s3d.at(s3d.box("shade_panel", 1780, 12, 1535), y=-2, z=30), *FABRIC
    )
    shade_panel = s3d.group("shade_panel", dowel, panel)
    s3d.joint(
        "shade_raise",
        shade_panel,
        on=s3d.bbox(valance, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1400),
    )

    return s3d.assembly("blind_roller_wide_1800", valance, chain, shade_panel)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_roller_wide_1800.glb")
