"""blind_vertical_1800_split — center-parting sideways-sliding vertical blinds.

1820x110x1620mm, window back at +Y, front at -Y. Brushed aluminium headrail track
(1820x70x60mm at z=1560..1620, aluminium #D8DDE2); left and right carrier banks of 9 angled
vertical louver vanes each (each 96x12x1550mm, fabric #E6E0D5) parting symmetrically outward
via s3d.joint('slats_slide_l', bank_l, kind='prismatic', axis='-X', range=(0, 680)) and
s3d.joint('slats_slide_r', bank_r, kind='prismatic', axis='X', range=(0, 680)).
"""
import sand3d as s3d

W, T, H = 1820, 110, 1620
ALU = ("aluminium", "#D8DDE2")
FABRIC = ("fabric", "#E6E0D5")

PIECE_META = {
    "mass_kg": {"slats_slide_l": 8.0, "slats_slide_r": 8.0},
}

VANE_Z0 = 0  # vanes 0..1550, carriers embed into the headrail


def bank(name, sign):
    carrier = s3d.material(
        s3d.at(s3d.box(name + "_carrier", 810, 30, 30),
               x=sign * 405, y=0, z=1536),
        *ALU,
    )
    parts = [carrier]
    for i in range(9):
        xc = sign * (45 + i * 90)
        parts.append(s3d.material(
            s3d.at(s3d.box("vane", 96, 12, 1550), x=xc, y=0, z=VANE_Z0, rz=18),
            *FABRIC,
        ))
    return s3d.group(name, *parts)


def build():
    headrail = s3d.material(
        s3d.at(s3d.box("headrail", W, 70, 60), y=+10, z=H - 60), *ALU
    )
    bracket_f = s3d.material(
        s3d.at(s3d.box("bracket_front", 40, 70, 50), x=-W / 2 + 60, y=-20, z=H - 55),
        *ALU,
    )
    bracket_b = s3d.material(
        s3d.at(s3d.box("bracket_back", 40, 70, 50), x=+W / 2 - 60, y=+20, z=H - 55),
        *ALU,
    )

    bank_l = bank("bank_l", -1)
    bank_r = bank("bank_r", +1)
    s3d.joint("slats_slide_l", bank_l, on=s3d.bbox(headrail, "-X-Z"),
              kind="prismatic", axis="-X", range=(0, 680))
    s3d.joint("slats_slide_r", bank_r, on=s3d.bbox(headrail, "+X-Z"),
              kind="prismatic", axis="X", range=(0, 680))

    return s3d.assembly(
        "blind_vertical_1800_split", headrail, bracket_f, bracket_b, bank_l, bank_r
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_vertical_1800_split.glb")
