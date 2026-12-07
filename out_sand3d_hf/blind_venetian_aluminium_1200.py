"""blind_venetian_aluminium_1200 — white aluminium horizontal mini-blind Venetian shade.

1200x65x1440mm, wall back at +Y, front at -Y. Painted white aluminium headrail
(1200x60x55mm at z=1385..1440, painted_metal #F1F3F4) with twin tilt/lift pull cords and
tassel knobs; moving bank of 20 horizontal slats (each 1184x38x10mm pitched 18 deg, spaced
66mm apart with twin vertical lift cords and weighted bottom bar) raising cleanly upward
along Z via s3d.joint('blind_raise', slat_stack, kind='prismatic', axis='Z', range=(0, 1140)).
"""
import sand3d as s3d

W, T, H = 1200, 65, 1440
METAL = ("painted_metal", "#F1F3F4")
CORD = ("fabric", "#D8D8D0")

PIECE_META = {
    "mass_kg": {"blind_raise": 6.5},
}


def build():
    headrail = s3d.material(
        s3d.at(s3d.box("headrail", W, 60, 55), y=0, z=H - 55), *METAL
    )
    cord_l = s3d.material(
        s3d.at(s3d.box("lift_cord_l", 10, 10, 1089), x=-W / 2 + 90, y=-10, z=300),
        *CORD,
    )
    cord_r = s3d.material(
        s3d.at(s3d.box("lift_cord_r", 10, 10, 1089), x=+W / 2 - 90, y=-10, z=300),
        *CORD,
    )
    tassel_l = s3d.material(
        s3d.at(s3d.cylinder("tassel_l", 22, 60), x=-W / 2 + 90, y=-24, z=623), *CORD
    )
    tassel_r = s3d.material(
        s3d.at(s3d.cylinder("tassel_r", 22, 60), x=+W / 2 - 90, y=-24, z=623), *CORD
    )

    slats = []
    for i in range(20):
        zc = 1300 - i * 66
        slats.append(s3d.material(
            s3d.at(s3d.box("slat", 1184, 38, 10), y=0, z=zc - 5, rx=18),
            *METAL,
        ))
    for cx in (-W / 2 + 90, W / 2 - 90):
        slats.append(s3d.material(
            s3d.at(s3d.box("ladder_cord", 10, 10, 1322), x=cx, y=+8, z=8),
            *CORD,
        ))
    slats.append(s3d.material(
        s3d.at(s3d.box("bottom_bar", 1174, 30, 26), y=0, z=0), *METAL,
    ))
    slat_stack = s3d.group("slat_stack", *slats)
    s3d.joint(
        "blind_raise",
        slat_stack,
        on=s3d.bbox(headrail, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1140),
    )

    return s3d.assembly(
        "blind_venetian_aluminium_1200",
        headrail, cord_l, cord_r, tassel_l, tassel_r, slat_stack,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_venetian_aluminium_1200.glb")
