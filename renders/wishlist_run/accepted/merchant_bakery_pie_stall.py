"""Medieval Bakery & Pie Stall 1820x1140x2200 mm seated at z=0: pine timber stall with
gingham awning, tiered trays of loaves, tarts, and meat pies."""
import sand3d as s3d

W, D, H = 1820, 1140, 2200
PINE = ("pine", "#a87c4c")
GINGHAM = ("fabric", "#e85848")
CREAM = ("fabric", "#f2e8d5")
CRUST = ("oak", "#c98f4e")
PIE_RED = ("oak", "#8a4a2a")


def build():
    parts = []
    # four corner posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"post_{sx}_{sy}", 90, 90, 2000), *PINE),
                x=sx * (W / 2 - 45), y=sy * (D / 2 - 45), z=0))
    # counter body with recessed front serving bay
    body = s3d.box("counter_body", W - 180, D - 200, 860)
    body = s3d.cut(body, s3d.at(s3d.box("serving_bay", 1200, 260, 560), y=-(D - 200) / 2, z=180))
    parts.append(s3d.at(s3d.material(body, *PINE), z=0))
    # counter top slab
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", W - 120, D - 120, 60), *PINE), z=860))
    # gingham awning: sloped red roof + cream valance skirt
    roof = s3d.at(s3d.material(s3d.box("awning_roof", W, D - 100, 40), *GINGHAM),
                  z=2020, rx=-12)
    parts.append(roof)
    parts.append(s3d.at(s3d.material(s3d.box("awning_valance", W - 200, 30, 160), *CREAM),
                        y=-(D - 100) / 2 + 20, z=1880))
    # ridge beam tying roof to posts
    parts.append(s3d.at(s3d.material(s3d.box("ridge_beam", W - 200, 80, 80), *PINE), z=2120))
    # tiered trays of baked goods on the counter
    for i, tx in enumerate((-560, 0, 560)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tray_{i}", 420, 300, 40), *PINE),
                            x=tx, y=-100, z=920))
        for j in range(3):
            parts.append(s3d.at(s3d.material(
                s3d.box(f"good_{i}_{j}", 110, 110, 90), *(PIE_RED if i == 2 else CRUST)),
                x=tx - 130 + j * 130, y=-100, z=960))
    return s3d.assembly("merchant_bakery_pie_stall", *parts)
