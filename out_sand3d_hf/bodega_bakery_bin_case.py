"""bodega_bakery_bin_case — 900x560x1650 mm self-serve bakery roll & bagel display."""
import sand3d as s3d

OAK = ("oak", "#B88952")
GLASS = ("glass", "#E6F4F6")
CHROME = ("chrome", "#CDD4DA")
STEEL = ("brushed_steel", "#B8BFC6")
DOUGH = ("foam", "#D49B54")


def build():
    parts = []
    # oak pedestal with recessed tongs pocket
    ped = s3d.at(s3d.box("oak_pedestal", 900, 560, 560), z=0)
    pocket_notch = s3d.at(s3d.box("pocket_notch_cut", 200, 60, 116), y=-250, z=420)
    inner_void = s3d.at(s3d.box("pedestal_void_cut", 700, 340, 400), y=110, z=80)
    ped = s3d.cut(ped, pocket_notch, inner_void)
    parts.append(s3d.material(ped, *OAK))
    parts.append(s3d.material(
        s3d.at(s3d.box("tongs_pocket", 200, 52, 116), y=-246, z=420), *STEEL))

    # 3 stacked chambers with individual top-hinged lift flaps
    for i, tag in enumerate(("bot", "mid", "top")):
        z0 = 560 + i * 365
        side_h = 365 if i < 2 else 360
        back = s3d.at(s3d.box(f"chamber_back_{tag}", 860, 20, 330), y=270, z=z0)
        parts.append(s3d.material(back, *OAK))
        for sx in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"chamber_side_{tag}_{sx}", 20, 560, side_h), x=sx * 440, z=z0), *OAK))
        slab = s3d.at(s3d.box(f"chamber_top_{tag}", 860, 560, 30), z=z0 + 330)
        parts.append(s3d.material(slab, *OAK))
        # tray + goods
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tray_{tag}", 860, 480, 14), z=z0 + 40), *STEEL))
        for j in range(2):
            x = -210 + j * 420
            with s3d.facets(8):
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"roll_{tag}_{j}", 120, 90), x=x, y=20, z=z0 + 48), *DOUGH))
                parts.append(s3d.material(
                    s3d.at(s3d.torus(f"bagel_{tag}_{j}", 130, 40), x=x + 105, y=-140, z=z0 + 34), *DOUGH))
        # top-hinged glass lift flap with chrome pull bar
        flap = s3d.at(s3d.box(f"flap_pane_{tag}", 860, 14, 190), y=-273, z=z0 + 140)
        bar = s3d.at(s3d.cylinder(f"flap_pull_bar_{tag}", 22, 800), x=-400, y=-269, z=z0 + 150, ry=90)
        with s3d.facets(8):
            bar = s3d.material(bar, *CHROME)
        flap = s3d.material(flap, *GLASS, opacity=0.32)
        leaf = s3d.group(f"flap_leaf_{tag}", flap, bar)
        s3d.joint(f"flap_{tag}", leaf, on=s3d.bbox(slab, "-Y-Z"),
                  kind="revolute", axis="X", range=(0, 80))
        parts.append(leaf)

    return s3d.assembly("bodega_bakery_bin_case", *parts)
