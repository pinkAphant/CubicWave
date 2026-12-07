"""blind_venetian_wide_1800 — wide white birch-style Venetian horizontal blinds.

1800x75x1600mm, window back at +Y, front at -Y. Clean white painted birch valance and
headrail (1800x75x70mm at z=1530..1600, birch #EFECE6); moving assembly of 22 horizontal
slats (each 1780x50x10mm, three vertical ladder tapes, weighted chamfered bottom rail)
raising along Z via s3d.joint('blind_raise', slat_stack, kind='prismatic', axis='Z',
range=(0, 1280)).
"""
import sand3d as s3d

W, T, H = 1800, 75, 1600
BIRCH = ("birch", "#EFECE6")
TAPE = ("fabric", "#DDD6C8")

PIECE_META = {
    "mass_kg": {"blind_raise": 18.0},
}


def build():
    headrail = s3d.material(
        s3d.at(s3d.box("headrail", W, T, 70), y=0, z=H - 70), *BIRCH
    )
    cords = [
        s3d.material(
            s3d.at(s3d.box("lift_cord", 10, 10, 1234), x=cx, y=-10, z=300),
            *TAPE,
        )
        for cx in (-400, 0, +400)
    ]

    slats = []
    for i in range(22):
        zc = 1440 - i * 64
        slats.append(s3d.material(
            s3d.at(s3d.box("slat", 1780, 50, 10), y=0, z=zc - 5, rx=12),
            *BIRCH,
        ))
    for cx in (-W / 2 + 110, 0, W / 2 - 110):
        slats.append(s3d.material(
            s3d.at(s3d.box("ladder_tape", 18, 10, 1432), x=cx, y=+10, z=8),
            *TAPE,
        ))
    bottom = s3d.material(
        s3d.at(s3d.box("bottom_rail", 1770, 54, 30), y=0, z=0), *BIRCH,
    )
    slats.append(s3d.chamfer(bottom, 6, edges="all"))
    slat_stack = s3d.group("slat_stack", *slats)
    s3d.joint(
        "blind_raise",
        slat_stack,
        on=s3d.bbox(headrail, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1280),
    )

    return s3d.assembly("blind_venetian_wide_1800", headrail, *cords, slat_stack)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_venetian_wide_1800.glb")
