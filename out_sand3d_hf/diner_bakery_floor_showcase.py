"""diner_bakery_floor_showcase - 1500x820x1340 mm freestanding refrigerated pie/cake display."""
import sand3d as s3d

W, D, H = 1500, 820, 1340
WALNUT = ("walnut", "#5B3C26")
BRASS = ("brass", "#C8A24E")
GLASS = ("glass", "#E2F2F6")
CAKE = ("foam", "#F5E6CC")
PINK = ("foam", "#E8A0B4")
CHOC = ("foam", "#6B3E26")
PIE = ("foam", "#D89E54")
LIGHT = ("light", "#FFF4D8")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # dark walnut compressor cabinet z=0..560 with protruding plinth + toe
    p.append(_b("compressor_cabinet", W, D, 500, WALNUT, z=60))
    p.append(_b("cabinet_plinth", W - 60, D, 60, ("painted_metal", "#22252A"), z=0))
    p.append(_b("brass_base_trim", W, D - 10, 24, BRASS, z=560))

    # angled glass upper showcase z=560..1340
    PROF = [(-(D / 2 - 30), 584), (-(D / 2 - 30), 700), (-(D / 2 - 130), 1300),
            (-(D / 2 - 130), 1180)]  # (y, z)
    L = W - 60
    front = s3d.extrude("showcase_sloped_glass", s3d.poly([(-zz, yy) for yy, zz in PROF]), L)
    front = s3d.at(front, ry=90, x=-L // 2)
    p.append(s3d.material(front, *GLASS, opacity=0.28))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"showcase_side_glass_{tag}", 8, D - 240, 660, GLASS,
                    x=sx * (W / 2 - 24), y=-40, z=620))
        p.append(_b(f"showcase_post_{tag}", 30, 30, 760, WALNUT,
                    x=sx * (W / 2 - 35), y=D / 2 - 60, z=580))
    p.append(_b("showcase_top", W - 40, D - 140, 30, WALNUT, z=1290))
    p.append(_b("showcase_cornice", W, D - 160, 40, BRASS, z=1300))
    # warm interior light bar
    p.append(_b("interior_light_bar", W - 200, 24, 18, LIGHT, y=120, z=1272))

    # 3 illuminated glass shelves (ends embedded in side glass) with cakes/pastries
    with s3d.facets(8):
        for i, z in enumerate((700, 920, 1140)):
            p.append(_b(f"glass_shelf_{i}", W - 44, D - 320, 12, GLASS, y=-80, z=z))
            # two-layer cake with frosting
            p.append(s3d.at(s3d.material(s3d.cylinder(f"cake_{i}_lower", 200, 90), *CAKE),
                            x=-400, y=-100, z=z + 12))
            p.append(s3d.at(s3d.material(s3d.cylinder(f"cake_{i}_upper", 150, 70), *PINK),
                            x=-400, y=-100, z=z + 102))
            # pie platter
            p.append(s3d.at(s3d.material(s3d.cylinder(f"platter_{i}", 260, 20), *BRASS),
                            x=60, y=-80, z=z + 12))
            wedge = s3d.wedge(f"platter_pie_{i}", 150, 150, 70, top=0)
            p.append(s3d.at(s3d.material(wedge, *PIE), x=40, y=-110, z=z + 32))
            # chocolate cylinder pastry stack
            p.append(s3d.at(s3d.material(s3d.cylinder(f"choc_stack_{i}", 150, 130), *CHOC),
                            x=420, y=-60, z=z + 12))

    # twin rear glass service doors (glass inset from rail ends)
    door_anchor = {"l": p[7], "r": p[8]}
    for sx, tag, axis in ((-1, "l", "-Z"), (1, "r", "Z")):
        cx = sx * 350
        dr = [
            _b(f"rear_door_{tag}_glass", 620, 8, 600, GLASS, x=cx, y=D / 2 - 45, z=640),
            _b(f"rear_door_{tag}_top", 700, 20, 20, BRASS, x=cx, y=D / 2 - 45, z=1252),
            _b(f"rear_door_{tag}_bot", 700, 20, 20, BRASS, x=cx, y=D / 2 - 45, z=608),
        ]
        leaf = s3d.group(f"case_rear_door_{tag}_leaf", *dr)
        s3d.joint(f"case_rear_door_{tag}", leaf,
                  on=s3d.bbox(door_anchor[tag], "-X-Z" if tag == "l" else "+X-Z"),
                  kind="revolute", axis=axis, range=(0, 100))
        p.append(leaf)
    return s3d.assembly("diner_bakery_floor_showcase", *p)
