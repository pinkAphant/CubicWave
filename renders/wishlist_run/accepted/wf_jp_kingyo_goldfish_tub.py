"""Kingyo-sukui goldfish scooping basin with 12 orange fish and paper scoops."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
WATER = ("water", "#4CA8C8")
ORANGE = ("plastic", "#F56218")
PAPER = ("fabric", "#F4F2EC")

W, D, H = 1200, 900, 780


def build():
    parts = []
    # Four corner pine legs (z=0..420)
    for i, (lx, ly) in enumerate(((-540, -390), (540, -390), (-540, 390), (540, 390))):
        parts.append(s3d.at(s3d.material(s3d.box(f"basin_leg_{i}", 60, 60, 420), *PINE), x=lx, y=ly, z=0))

    # Open-top pine basin tub (z=420..780)
    tub_outer = s3d.at(s3d.material(s3d.box("basin_tub", W, D, 360), *PINE), z=420)
    tub_cav = s3d.at(s3d.box("basin_cavity", W - 80, D - 80, 320), z=460)
    parts.append(s3d.cut(tub_outer, tub_cav))

    # Water surface (z=680..720)
    parts.append(s3d.at(s3d.material(s3d.box("basin_water", W - 84, D - 84, 40), *WATER), z=680))

    # 12 orange goldfish (60x60x40) resting on water surface at z=720..760
    with s3d.facets(4):
        for i in range(12):
            fx = -420 + (i % 6) * 168
            fy = -180 if i < 6 else 180
            parts.append(s3d.at(s3d.material(s3d.sphere(f"goldfish_{i}", 60), *ORANGE), x=fx, y=fy, z=720))

    # 4 folded poi paper scoops resting on the rim (z=740..780)
    for i, (px, py) in enumerate(((-480, -340), (480, -340), (-480, 340), (480, 340))):
        parts.append(s3d.at(s3d.material(s3d.box(f"paper_scoop_{i}", 120, 120, 40), *PAPER), x=px, y=py, z=740))

    return s3d.assembly("wf_jp_kingyo_goldfish_tub", *parts)
