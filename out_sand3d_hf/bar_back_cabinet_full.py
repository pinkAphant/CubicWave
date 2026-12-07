"""bar_back_cabinet_full - 1800x560x2240 mm tavern back-bar walnut and mirror display hutch."""
import sand3d as s3d

W, D, H = 1800, 560, 2240
WALNUT = ("walnut", "#54341E")
BRASS = ("brass", "#C8A24E")
MIRROR = ("glass", "#C6DCE4")
GREEN = ("glass", "#2A5A3A")
AMBER = ("glass", "#7A4A1E")
PURPLE = ("glass", "#5A2A6A")
CLEAR = ("glass", "#B8CCD4")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # lower service credenza: plinth z=0..60, body z=60..900 (hollowed)
    p.append(_b("credenza_plinth", W - 60, D - 20, 60, ("painted_metal", "#22252A"), z=0))
    body = _b("credenza_body", W, D, 840, WALNUT, z=60)
    cavity = _b("credenza_cavity_tool", W - 120, D - 120, 720, WALNUT, z=140)
    body = s3d.cut(body, cavity)
    p.append(body)
    p.append(_b("credenza_counter", W, D, 40, WALNUT, z=900))

    # twin panelled doors hinged on the credenza body
    for sx, tag, axis in ((-1, "l", "-Z"), (1, "r", "Z")):
        cx = sx * (W / 4 - 25)
        dr = [
            _b(f"backbar_door_{tag}_panel", W / 2 - 100, 26, 760, WALNUT,
               x=cx, y=-(D / 2 - 40), z=100),
            _b(f"backbar_door_{tag}_inset", W / 2 - 220, 12, 580,
               ("walnut", "#462A16"), x=cx, y=-(D / 2 - 52), z=190),
            _b(f"backbar_door_{tag}_knob", 30, 30, 30, BRASS,
               x=cx + sx * (W / 4 - 140), y=-(D / 2 - 58), z=480),
        ]
        leaf = s3d.group(f"backbar_door_{tag}_leaf", *dr)
        s3d.joint(f"backbar_door_{tag}", leaf,
                  on=s3d.bbox(body, "-X-Y-Z" if tag == "l" else "+X-Y-Z"),
                  kind="revolute", axis=axis, range=(0, 105))
        p.append(leaf)

    # upper pilaster-framed mirror arch panel z=900..2240
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"pilaster_{tag}", 70, 90, 1200, WALNUT,
                    x=sx * (W / 2 - 40), y=60, z=940))
    p.append(_b("upper_back_panel", W - 140, 40, 1200, ("walnut", "#462A16"),
                y=D / 2 - 40, z=940))
    p.append(_b("mirror_panel", W - 200, 20, 1180, MIRROR, y=D / 2 - 74, z=1000))
    # crown cornice
    p.append(_b("crown_cornice", W, D - 60, 90, WALNUT, z=2150))
    p.append(_b("cornice_brass_band", W - 16, D - 50, 20, BRASS, z=2140))

    # 3 brass-railed bottle shelves with colored liquor bottles
    bottle_glasses = [GREEN, AMBER, PURPLE, CLEAR]
    with s3d.facets(8):
        for i, z in enumerate((1050, 1350, 1650)):
            p.append(_b(f"bottle_shelf_{i}", W - 220, 280, 24, WALNUT, y=80, z=z))
            p.append(_b(f"shelf_brass_rail_{i}", W - 220, 14, 60, BRASS,
                        y=-30, z=z + 24))
            for k in range(6):
                x = -660 + k * 264
                col = bottle_glasses[(i + k) % 4]
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"bottle_{i}_{k}_body", 64, 220), *col),
                    x=x, y=80, z=z + 24))
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"bottle_{i}_{k}_neck", 26, 90), *col),
                    x=x, y=80, z=z + 244))
    return s3d.assembly("bar_back_cabinet_full", *p)
