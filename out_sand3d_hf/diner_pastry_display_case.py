"""diner_pastry_display_case - 920x560x660 mm countertop refrigerated glass pastry showcase."""
import sand3d as s3d

W, D, H = 920, 560, 660
STEEL = ("brushed_steel", "#C4CCD2")
CHROME = ("chrome", "#DDE4EA")
GLASS = ("glass", "#E2F2F6")
PIE = ("foam", "#D89E54")
CAKE = ("foam", "#F5E6CC")
CHOC = ("foam", "#6B3E26")
LIGHT = ("light", "#FFF2D0")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # refrigerated plinth z=0..140 + protruding toe kick
    p.append(_b("refrigerated_plinth", W, D, 140, STEEL, z=0))
    # case floor deck
    p.append(_b("case_floor_deck", W - 28, D - 28, 20, STEEL, z=140))

    # sloped front glass: profile as (-z, y), extruded along X
    PROF = [(-268, 160), (-268, 240), (-216, 640), (-216, 560)]  # (y, z)
    L = W - 28
    front = s3d.extrude("front_sloped_glass", s3d.poly([(-zz, yy) for yy, zz in PROF]), L)
    front = s3d.at(front, ry=90, x=-L // 2)
    p.append(s3d.material(front, *GLASS, opacity=0.28))
    # side glass panels
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_glass_{tag}", 8, D - 60, 470, GLASS, x=sx * (W / 2 - 24), z=170))
    # top glass
    p.append(_b("top_glass", W - 28, D - 28, 8, GLASS, z=652))
    # chrome mullions: front edges, top frame, rear posts
    p.append(_b("mullion_front_low", W - 24, 14, 90, CHROME, y=-262, z=160))
    p.append(_b("mullion_front_high", W - 24, 14, 56, CHROME, y=-212, z=596))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"mullion_side_{tag}", 14, D - 60, 14, CHROME,
                    x=sx * (W / 2 - 24), y=-20, z=638))
        # rear posts (door jambs)
        p.append(_b(f"rear_post_{tag}", 28, 28, 492, CHROME,
                    x=sx * (W / 2 - 32), y=252, z=160))
    p.append(_b("rear_lintel", W - 60, 28, 24, CHROME, y=252, z=626))

    # interior light strip
    p.append(_b("interior_light_strip", W - 120, 20, 16, LIGHT, y=180, z=636))

    # 3 tiered trays + pastries (trays on side brackets into mullions)
    with s3d.facets(8):
        for i, z in enumerate((260, 390, 520)):
            p.append(_b(f"bakery_tray_{i}", W - 140, D - 160, 18, STEEL, z=z))
            for sx, tx in ((-1, "l"), (1, "r")):
                p.append(_b(f"tray_{i}_bracket_{tx}", 44, 100, 18, CHROME,
                            x=sx * 410, z=z))
            # pie wedge
            wedge = s3d.wedge(f"pie_wedge_{i}", 130, 130, 70, top=0)
            p.append(s3d.at(s3d.material(wedge, *PIE), x=-280, y=-60, z=z + 18))
            # croissant: lofted blob
            cr = s3d.loft(f"croissant_{i}",
                          s3d.at(s3d.circle(50), z=z + 18),
                          s3d.at(s3d.circle(70), z=z + 30),
                          s3d.at(s3d.circle(45), z=z + 42))
            p.append(s3d.at(s3d.material(cr, *PIE), x=30, y=-60))
            # frosted cake cylinder
            p.append(s3d.at(s3d.material(s3d.cylinder(f"cake_{i}", 120, 90), *CAKE),
                            x=270, y=-40, z=z + 18))
            p.append(s3d.at(s3d.material(s3d.cylinder(f"cake_frosting_{i}", 126, 22), *CHOC),
                            x=270, y=-40, z=z + 100))

    # twin rear glass service doors (glass inset from rail ends)
    door_anchor = {"l": p[11], "r": p[12]}
    for sx, tag, axis in ((-1, "l", "-Z"), (1, "r", "Z")):
        cx = sx * 222
        dr = [
            _b(f"door_{tag}_glass", 360, 8, 430, GLASS, x=cx, y=252, z=180),
            _b(f"door_{tag}_rail_top", 400, 20, 20, CHROME, x=cx, y=252, z=622),
            _b(f"door_{tag}_rail_bot", 400, 20, 20, CHROME, x=cx, y=252, z=164),
            _b(f"door_{tag}_stile_in", 20, 20, 440, CHROME,
               x=cx - sx * 190, y=252, z=180),
        ]
        leaf = s3d.group(f"pastry_door_{tag}_leaf", *dr)
        s3d.joint(f"pastry_door_{tag}", leaf,
                  on=s3d.bbox(door_anchor[tag], "-X-Z" if tag == "l" else "+X-Z"),
                  kind="revolute", axis=axis, range=(0, 105))
        p.append(leaf)
    return s3d.assembly("diner_pastry_display_case", *p)
