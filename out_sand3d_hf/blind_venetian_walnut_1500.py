"""blind_venetian_walnut_1500 — wide dark walnut horizontal Venetian slat blinds.

1500x75x1540mm, window back at +Y, front at -Y. Beveled walnut valance box
(1500x75x75mm at z=1465..1540, walnut #5B3B22); moving blind assembly of 21 broad horizontal
walnut louvers (each 1480x50x10mm, pitched 15 deg, three dark cloth ladder tapes
fabric #332720, heavy walnut bottom bar) sliding up-and-down via
s3d.joint('blind_raise', slat_stack, kind='prismatic', axis='Z', range=(0, 1220)).
"""
import sand3d as s3d

W, T, H = 1500, 75, 1540
WALNUT = ("walnut", "#5B3B22")
TAPE = ("fabric", "#332720")

PIECE_META = {
    "mass_kg": {"blind_raise": 15.0},
}


def build():
    valance = s3d.material(
        s3d.at(s3d.box("valance", W, T, 75), y=0, z=H - 75), *WALNUT
    )
    valance = s3d.chamfer(valance, 6, edges="all")
    cords = [
        s3d.material(
            s3d.at(s3d.box("lift_cord", 10, 10, 1170), x=cx, y=-10, z=300),
            *TAPE,
        )
        for cx in (-370, +370)
    ]

    slats = []
    for i in range(21):
        zc = 1380 - i * 64
        slats.append(s3d.material(
            s3d.at(s3d.box("walnut_louver", 1480, 50, 10), y=0, z=zc - 5, rx=15),
            *WALNUT,
        ))
    for cx in (-W / 2 + 100, 0, W / 2 - 100):
        slats.append(s3d.material(
            s3d.at(s3d.box("ladder_tape", 18, 10, 1372), x=cx, y=+10, z=8),
            *TAPE,
        ))
    slats.append(s3d.material(
        s3d.at(s3d.box("bottom_bar", 1470, 54, 30), y=0, z=0), *WALNUT,
    ))
    slat_stack = s3d.group("slat_stack", *slats)
    s3d.joint(
        "blind_raise",
        slat_stack,
        on=s3d.bbox(valance, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1220),
    )

    return s3d.assembly("blind_venetian_walnut_1500", valance, *cords, slat_stack)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_venetian_walnut_1500.glb")
