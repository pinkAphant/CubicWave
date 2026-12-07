"""salon_shampoo_wash_chair - 660x1280x960 mm backwash reclining shampoo chair + ceramic basin."""
import sand3d as s3d

W, D, H = 660, 1280, 960
BLACKMETAL = ("painted_metal", "#22252A")
CERAMIC = ("ceramic", "#1F2226")
LEATHER = ("leather", "#2A2D32")
CHROME = ("chrome", "#DDE4EA")
RUBBER = ("rubber", "#3A3E44")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # plumbing pedestal column + wide cap under the basin
    p.append(_b("pedestal_base", 300, 300, 60, BLACKMETAL, y=0, z=0))
    with s3d.facets(12):
        p.append(s3d.at(s3d.material(
            s3d.cylinder("pedestal_column", 110, 620), *BLACKMETAL),
            y=0, z=60))
    p.append(_b("pedestal_cap", 240, 660, 50, BLACKMETAL, y=-180, z=680))

    # hollowed tilted ceramic shampoo basin (revolved shell), seated on cap
    prof = [(0, 0), (220, 0), (250, 50), (260, 120), (235, 150), (0, 150)]
    bowl = s3d.revolve("wash_basin_outer", s3d.poly(prof))
    bowl = s3d.shell(bowl, 22, open="+Z")
    bowl = s3d.at(bowl, x=0, y=-340, z=754, rx=15)
    p.append(s3d.material(bowl, *CERAMIC))
    # contoured neck rest at the bowl front rim
    neck = _b("neck_rest", 240, 110, 60, RUBBER, x=0, y=-582, z=800, rx=15)
    s3d.chamfer(neck, 22, edges="all")
    p.append(neck)
    # chrome sprayer faucet rising at the bowl rear
    with s3d.facets(10):
        p.append(s3d.at(s3d.material(
            s3d.cylinder("faucet_riser", 36, 220), *CHROME), x=210, y=-120, z=640))
        spout = s3d.wire("faucet_spout", [
            (210, -120, 860), (210, -260, 900), (90, -330, 880)], 28)
        p.append(s3d.material(spout, *CHROME))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("sprayer_head", 48, 80), *CHROME), x=90, y=-330, z=840))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("sprayer_hose", 24, 200), *("rubber", "#26292D")),
            x=230, y=-60, z=620, rx=40))

    # reclined client chair
    seat = _b("chair_seat", 520, 520, 110, LEATHER, x=0, y=350, z=340)
    s3d.chamfer(seat, 30, edges="all")
    p.append(seat)
    back = _b("chair_backrest", 520, 130, 400, LEATHER, x=0, y=459, z=400, rx=-18)
    s3d.chamfer(back, 30, edges="all")
    p.append(back)
    calf = _b("calf_rest", 480, 300, 90, LEATHER, x=0, y=120, z=250, rx=18)
    s3d.chamfer(calf, 25, edges="all")
    p.append(calf)
    p.append(_b("chair_pedestal", 200, 200, 280, BLACKMETAL, y=350, z=60))
    # chrome tube armrests + posts + seat-side brackets
    with s3d.facets(8):
        for sx, tag in ((-1, "l"), (1, "r")):
            arm = s3d.wire(f"armrest_{tag}", [
                (sx * 317, 140, 330), (sx * 317, 340, 430),
                (sx * 317, 560, 590)], 26)
            p.append(s3d.material(arm, *CHROME))
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"armrest_post_{tag}", 26, 120), *CHROME),
                x=sx * 317, y=340, z=320))
            p.append(_b(f"armrest_bracket_{tag}", 60, 40, 30, CHROME,
                        x=sx * 290, y=340, z=415))
    return s3d.assembly("salon_shampoo_wash_chair", *p)
