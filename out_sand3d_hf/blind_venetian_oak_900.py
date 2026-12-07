"""blind_venetian_oak_900 — warm oak horizontal Venetian slat blinds.

900x70x1240mm, window back at +Y, front at -Y. Oak-clad cornice valance and steel headrail
box (900x70x65mm at z=1175..1240, oak #A57848) with left tilt wand rod; moving slat stack of
18 horizontal oak slats (each 884x48x10mm pitched 15 deg, spaced vertically at 62mm centers,
linked by twin vertical ladder tapes & heavy chamfered bottom rail 884x52x26mm) raising
smoothly upward along Z via s3d.joint('blind_raise', slat_stack, kind='prismatic', axis='Z',
range=(0, 960)).
"""
import sand3d as s3d

W, T, H = 900, 70, 1240
OAK = ("oak", "#A57848")
TAPE = ("fabric", "#E8E0D2")
STEEL = ("brushed_steel", "#B9BEC4")

PIECE_META = {
    "mass_kg": {"blind_raise": 7.8},
}


def build():
    cornice = s3d.material(
        s3d.at(s3d.box("cornice", W, T, 65), y=0, z=H - 65), *OAK
    )
    wand = s3d.material(
        s3d.at(s3d.cylinder("tilt_wand", 14, 710), x=-W / 2 + 40, y=-20, z=475),
        *STEEL,
    )

    slats = []
    for i in range(18):
        zc = 1100 - i * 62
        slats.append(s3d.material(
            s3d.at(s3d.box("oak_slat", 884, 48, 10), y=0, z=zc - 5, rx=15),
            *OAK,
        ))
    for cx in (-W / 2 + 80, W / 2 - 80):
        slats.append(s3d.material(
            s3d.at(s3d.box("ladder_tape", 16, 10, 1102), x=cx, y=+10, z=8),
            *TAPE,
        ))
    bottom = s3d.material(
        s3d.at(s3d.box("bottom_rail", 874, 52, 26), y=0, z=0), *OAK,
    )
    bottom = s3d.chamfer(bottom, 6, edges="all")
    slats.append(bottom)
    slat_stack = s3d.group("slat_stack", *slats)
    s3d.joint(
        "blind_raise",
        slat_stack,
        on=s3d.bbox(cornice, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 960),
    )

    return s3d.assembly("blind_venetian_oak_900", cornice, wand, slat_stack)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_venetian_oak_900.glb")
