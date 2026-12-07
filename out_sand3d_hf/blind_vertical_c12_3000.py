"""C12 three-metre split-draw vertical blinds, 3000 x 120 x 2200 mm."""
import sand3d as s3d

W, D, H = 3000, 120, 2200
VANE_W, VANE_D, VANE_H = 100, 12, 2100
ALUMINIUM = ("aluminium", "#E5E8EC")
FABRIC = ("fabric", "#DFD9CE")

PIECE_META = {"mass_kg": {"slats_slide_l": 12.0, "slats_slide_r": 12.0}}


def _bank(name, sign):
    carrier = s3d.at(s3d.material(s3d.box(name + "_carrier", 1400, 24, 24), *ALUMINIUM),
                     x=sign * 750, y=10, z=2096)
    vanes = []
    for i in range(14):
        x = sign * (50 + i * 100)
        vanes.append(s3d.at(s3d.material(s3d.box(f"{name}_vane_{i:02d}", VANE_W, VANE_D, VANE_H), *FABRIC),
                            x=x, y=-8, z=0, rz=sign * 12))
    return s3d.group(name, carrier, *vanes)


def build():
    rail = s3d.at(s3d.material(s3d.box("aluminium_headrail_track", W, 96, 80), *ALUMINIUM),
                  y=12, z=2120)
    valance = s3d.box("mitered_front_valance", W, 24, 80)
    valance = s3d.at(s3d.material(s3d.chamfer(valance, 6), *ALUMINIUM), y=-48, z=2120)
    left = _bank("bank_l", -1)
    right = _bank("bank_r", 1)
    s3d.joint("slats_slide_l", left, on=s3d.bbox(rail, "-X-Z"),
              kind="prismatic", axis="-X", range=(0, 1100))
    s3d.joint("slats_slide_r", right, on=s3d.bbox(rail, "+X-Z"),
              kind="prismatic", axis="X", range=(0, 1100))
    return s3d.assembly("blind_vertical_c12_3000", rail, valance, left, right)
