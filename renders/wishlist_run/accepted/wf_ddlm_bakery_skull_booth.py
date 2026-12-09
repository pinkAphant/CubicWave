"""Sugar-skull and pan-de-muerto market booth with tiered glass display."""
import sand3d as s3d

PINE = ("pine", "#B8864E")
PURPLE = ("fabric", "#6E2585")
GOLD = ("brass", "#D6A84C")
GLASS = ("glass", "#D8F0F4")
PASTEL = ("painted_metal", "#E87A9E")
BONE = ("ceramic", "#F2EAE0")

W, D, H = 1600, 900, 2250


def build():
    parts = []
    # Four corner timber posts seated at z=0
    for i, (px, py) in enumerate(((-760, -410), (760, -410), (-760, 410), (760, 410))):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{i}", 60, 60, 2080), *PINE), x=px, y=py, z=0))

    # Front counter with recessed display cavity
    counter = s3d.at(s3d.material(s3d.box("counter_body", 1460, 420, 880), *PINE), y=-220, z=0)
    cavity = s3d.at(s3d.box("display_cavity", 1340, 320, 360), y=-220, z=420)
    parts.append(s3d.cut(counter, cavity))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1520, 460, 40), *PINE), y=-220, z=880))

    # Tiered glass display case on counter
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 1340, 300, 320), *GLASS), y=-220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("display_shelf", 1320, 280, 20), *BONE), y=-220, z=580))
    for i, px in enumerate((-420, 0, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pastry_{i}", 180, 140, 120), *BONE), x=px, y=-220, z=440))

    # Back shelf
    parts.append(s3d.at(s3d.material(s3d.box("back_shelf", 1460, 220, 36), *PINE), y=320, z=1280))

    # Sloped purple fabric awning roof
    roof = s3d.at(s3d.material(s3d.box("awning_roof", 1600, 900, 40), *PURPLE), z=2080, rx=-10)
    parts.append(roof)
    parts.append(s3d.at(s3d.material(s3d.box("awning_valance", 1600, 24, 120), *PURPLE), y=-438, z=1940))

    # Papel picado trim banners along front valance
    for i in range(6):
        bx = -600 + i * 240
        parts.append(s3d.at(s3d.material(s3d.box(f"papel_{i}", 160, 12, 140), *(PASTEL if i % 2 == 0 else GOLD)), x=bx, y=-444, z=1820))

    return s3d.assembly("wf_ddlm_bakery_skull_booth", *parts)
