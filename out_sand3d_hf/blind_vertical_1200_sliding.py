"""blind_vertical_1200_sliding — sideways-sliding vertical louver window blinds.

1220x110x1520mm, window wall back at +Y, room face at -Y. Extruded white aluminium top
headrail track box (1220x70x60mm at z=1460..1520, aluminium #EAECEF) with wall brackets and
right-side wand rod; moving blind curtain assembly of 12 vertical overlapping plastic louver
slats (each 96x12x1450mm rotated 20 deg along Z, plastic #F2EFE9) linked along a top
carrier bar sliding sideways cleanly along the track via
s3d.joint('slats_slide', slats_group, kind='prismatic', axis='X', range=(0, 880)).
"""
import sand3d as s3d

W, T, H = 1220, 110, 1520
ALU = ("aluminium", "#EAECEF")
PLASTIC = ("plastic", "#F2EFE9")
STEEL = ("brushed_steel", "#B9BEC4")

PIECE_META = {
    "mass_kg": {"slats_slide": 9.0},
}


def build():
    headrail = s3d.material(
        s3d.at(s3d.box("headrail", W, 70, 60), y=+10, z=H - 60), *ALU
    )
    bracket_f = s3d.material(
        s3d.at(s3d.box("bracket_front", 40, 70, 50), x=-W / 2 + 60, y=-20, z=H - 55),
        *STEEL,
    )
    bracket_b = s3d.material(
        s3d.at(s3d.box("bracket_back", 40, 70, 50), x=+W / 2 - 60, y=+20, z=H - 55),
        *STEEL,
    )
    clip = s3d.material(
        s3d.at(s3d.box("wand_clip", 30, 22, 80), x=+W / 2 - 70, y=-36, z=1400), *STEEL
    )
    wand = s3d.material(
        s3d.at(s3d.cylinder("wand", 14, 800), x=+W / 2 - 70, y=-48, z=620), *STEEL
    )

    carrier = s3d.material(
        s3d.at(s3d.box("carrier_bar", 1100, 30, 30), y=-19, z=1446), *ALU
    )
    vanes = [carrier]
    for i in range(12):
        xc = -495 + i * 90
        vanes.append(s3d.material(
            s3d.at(s3d.box("vane", 96, 12, 1450), x=xc, y=0, z=0, rz=20),
            *PLASTIC,
        ))
    slats_group = s3d.group("slats_group", *vanes)
    s3d.joint(
        "slats_slide",
        slats_group,
        on=s3d.bbox(headrail, "-X-Z"),
        kind="prismatic",
        axis="X",
        range=(0, 880),
    )

    return s3d.assembly(
        "blind_vertical_1200_sliding", headrail, bracket_f, bracket_b, clip, wand,
        slats_group,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_vertical_1200_sliding.glb")
