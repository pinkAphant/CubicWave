"""Rolling pine kitchen prep island cart with drawer and two slatted racks 960x560x880mm."""
import sand3d as s3d

W, D, H = 960, 560, 880
PINE = ("pine", "#C69B66")
OAK = ("oak", "#A87A4A")
RUBBER = ("rubber", "#26292D")
STEEL = ("steel", "#4A5058")
CHROME = ("chrome", "#C9D1D8")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx)


def build():
    p = []
    with s3d.facets(8):
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                wheel = s3d.cylinder(f"caster_wheel_{tx}{ty}", 64, 30)
                p.append(s3d.at(s3d.material(wheel, *RUBBER),
                                x=sx * 420, y=sy * 220, z=32, rx=90))
                p.append(_b(f"caster_fork_{tx}{ty}", 44, 70, 80, STEEL,
                            x=sx * 420, y=sy * 220, z=56))
    # pine frame posts and aprons
    for sx, tx in ((-1, "l"), (1, "r")):
        for sy, ty in ((-1, "f"), (1, "b")):
            p.append(_b(f"post_{tx}{ty}", 44, 44, 664, PINE,
                        x=sx * 448, y=sy * 248, z=136))
    apron_front = _b("apron_front", 880, 30, 90, PINE, y=-248, z=750)
    p.append(apron_front)
    p.append(_b("apron_back", 880, 30, 90, PINE, y=248, z=750))
    p.append(_b("apron_left", 30, 460, 90, PINE, x=-448, z=750))
    p.append(_b("apron_right", 30, 460, 90, PINE, x=448, z=750))
    # oak cutting slab top z=840..880
    slab = _b("oak_top_slab", W, D, 40, OAK, z=840)
    s3d.chamfer(slab, 6, edges="all")
    p.append(slab)
    # chrome side push handle (+X end)
    for sy, ty in ((-1, "f"), (1, "b")):
        p.append(_b(f"handle_post_{ty}", 22, 22, 210, CHROME,
                    x=440, y=sy * 200, z=620))
    p.append(_b("handle_grip", 22, 420, 22, CHROME, x=440, z=830))
    # two open slatted lower shelves at z=160 / z=430 on pine side rails
    for lvl, z in enumerate((160, 430)):
        for sx, tag in ((-1, "l"), (1, "r")):
            p.append(_b(f"side_rail_{lvl}_{tag}", 30, 480, 16, PINE,
                        x=sx * 433, z=z + 3))
        for i in range(5):
            y = -220 + i * 110
            p.append(_b(f"shelf_{lvl}_slat_{i}", 900, 90, 24, PINE, y=y, z=z))
    # sliding cutlery drawer
    dr = []
    dr.append(_b("drawer_box", 780, 440, 100, PINE, y=-10, z=600))
    dr.append(_b("drawer_face", 780, 26, 120, PINE, y=-243, z=600))
    dr.append(_b("drawer_pull", 220, 14, 20, CHROME, y=-263, z=650))
    drawer = s3d.group("drawer_top_leaf", *dr)
    s3d.joint("drawer_top", drawer, on=s3d.bbox(apron_front, "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 320))
    return s3d.assembly("kitchen_island_rolling_cart", *p, drawer)
