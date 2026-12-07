"""diner_commercial_deep_fryer - 420x780x1180 mm twin-basket stainless deep fryer."""
import sand3d as s3d

W, D, H = 420, 780, 1180
STEEL = ("brushed_steel", "#C2C8CE")
CHROME = ("chrome", "#DDE4EA")
OIL = ("water", "#C88424")
BLUE = ("rubber", "#2664B8")
BLACK = ("painted_metal", "#23262B")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    with s3d.facets(10):
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"fryer_leg_{tx}{ty}", 48, 150), *CHROME),
                    x=sx * (W / 2 - 24), y=sy * (D / 2 - 50), z=0))
    # upright cabinet z=150..880 with deep open-top vat cavity
    body = _b("fryer_cabinet", W - 30, D, 730, STEEL, z=150)
    vat_cav = _b("vat_cavity_tool", W - 90, D - 140, 260, STEEL, z=620)
    body = s3d.cut(body, vat_cav)
    p.append(body)
    # amber oil fill resting in cavity floor
    p.append(_b("oil_vat", W - 100, D - 150, 80, OIL, z=620))

    # rear flue chimney z=880..1180
    p.append(_b("flue_chimney", W - 120, 260, 300, STEEL, y=D / 2 - 175, z=880))
    p.append(_b("flue_cap", W - 100, 280, 35, CHROME, y=D / 2 - 175, z=1140))

    # twin chrome wire fry baskets with blue dipped handles
    with s3d.facets(8):
        for sx, tag in ((-1, "l"), (1, "r")):
            bx = sx * 90
            by = -60
            p.append(_b(f"basket_floor_{tag}", 150, 260, 12, CHROME, x=bx, y=by, z=880))
            for dx, dy, w_, d_ in ((0, -125, 126, 12), (0, 125, 126, 12),
                                   (-69, 0, 12, 250), (69, 0, 12, 250)):
                p.append(_b(f"basket_rail_{tag}_{dx}_{dy}", w_, d_, 120, CHROME,
                            x=bx + dx, y=by + dy, z=892))
            # handle arm from basket front rail up to flue + rubber grip
            arm = s3d.wire(f"basket_arm_{tag}", [
                (bx, 65, 950), (bx, 160, 1040),
                (bx, 340, 1120)], 18)
            p.append(s3d.material(arm, *CHROME))
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"basket_grip_{tag}", 40, 130), *BLUE),
                x=bx, y=375, z=1120, rx=90))

    # lower gas-valve cavity + hinged front door
    door_parts = [
        _b("fryer_door_panel", W - 110, 24, 260, STEEL, x=0, z=0),
        _b("fryer_door_vent_0", 320, 10, 30, BLACK, x=0, y=0, z=60),
        _b("fryer_door_vent_1", 320, 10, 30, BLACK, x=0, y=0, z=130),
    ]
    door = s3d.group("fryer_control_door_leaf", *door_parts)
    s3d.at(door, x=0, y=-375, z=230)
    s3d.joint("fryer_control_door", door, on=s3d.bbox(body, "-Y-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    p.append(door)
    return s3d.assembly("diner_commercial_deep_fryer", *p)
